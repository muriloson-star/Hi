import json, os
HEAD='handwriting-necklace'; CART='birth-flower-necklace'
IMG=lambda n: f'shopify://shop_images/enerzen-{n}.jpg'
# Placeholder stock photos (Pexels licence) until real product photos exist; they do not show our engraving
PH=lambda n: f'shopify://shop_images/pexels-photo-{n}.jpg'
def blocks(lst):
    b={}; order=[]
    for i,(t,s) in enumerate(lst):
        k=f"{t.replace('-','_')}_{i+1}"; b[k]={"type":t,"settings":s}; order.append(k)
    return b,order
def sec(t,settings,blist=None,disabled=False):
    d={"type":t,"settings":settings}
    if blist is not None:
        d["blocks"],d["block_order"]=blocks(blist)
    if disabled: d["disabled"]=True
    return d
def tmpl(pairs):
    return {"sections":{k:v for k,v in pairs},"order":[k for k,_ in pairs]}

FORM='form="product-form-{{ section.id }}"'
CSS='<style>.ez-p{display:grid;gap:.6rem;margin:1.2rem 0 1.6rem}.ez-p label{font-size:1.2rem;letter-spacing:.08em;text-transform:uppercase}.ez-p input{font:inherit;font-size:1.5rem;padding:1.1rem 1.4rem;border:1px solid rgba(var(--color-foreground),.25);background:transparent;color:rgb(var(--color-foreground))}.ez-p p{font-size:1.3rem;opacity:.75;margin:.2rem 0 0}</style>'
HW_INPUT=CSS+'<div class="ez-p"><label for="ez-hw-{{ section.id }}">Their handwriting (photo or scan)</label><input id="ez-hw-{{ section.id }}" type="file" accept="image/*" name="properties[Handwriting]" '+FORM+'><label for="ez-bk-{{ section.id }}">Back engraving, optional</label><input id="ez-bk-{{ section.id }}" type="text" maxlength="20" placeholder="Up to 20 characters" name="properties[Back engraving]" '+FORM+'><p>No photo to hand? Order now and reply to your confirmation email with it. We email a proof within one business day, and nothing is engraved until you approve it.</p></div>'
BF_INPUT=CSS+'<div class="ez-p"><label for="ez-m-{{ section.id }}">Birth months, in order</label><input id="ez-m-{{ section.id }}" type="text" required maxlength="60" placeholder="e.g. March, July, November" name="properties[Birth months]" '+FORM+'><label for="ez-n-{{ section.id }}">Names for the back, optional</label><input id="ez-n-{{ section.id }}" type="text" maxlength="40" placeholder="e.g. Ava · Leo · Mia" name="properties[Names]" '+FORM+'><p>We email a proof within one business day. Nothing is engraved until you approve it.</p></div><script>document.addEventListener(\'submit\',function(e){var i=document.getElementById(\'ez-m-{{ section.id }}\');if(i&&e.target.getAttribute(\'id\')===i.getAttribute(\'form\')&&!i.value.trim()){e.preventDefault();e.stopImmediatePropagation();i.reportValidity();i.focus();}},true);</script>'

STAGES=[("stage",{"name":"Their handwriting","short":"Words","material":"From your photo or scan","text":"A note, a signature, a single word. We trace it by hand, so every loop and slant stays theirs."}),
 ("stage",{"name":"Fibre-laser engraving","short":"Engraving","material":"Cut into the metal, no ink","text":"The writing is engraved into the surface, not printed on it, so it won't rub off."}),
 ("stage",{"name":"The pendant","short":"Pendant","material":"925 sterling silver or 18k gold vermeil","text":"A slim bar or a small disc, sized to wear every day and to sit flat."}),
 ("stage",{"name":"Fine chain","short":"Chain","material":"Matching metal, adjustable","text":"Adjusts to sit at the collarbone or just below. The clasp is in the same metal as the pendant."})]
LAYERS_TEXT="<p>Four parts, from their words to the clasp. Nothing added for show.</p>"
STEPS=[("step",{"time":"When you order","title":"Send their handwriting","text":"Upload a photo of the note or signature, or email it after you order. Dark ink on plain paper works best, but old cards and letters are fine."}),
 ("step",{"time":"Within 1 business day","title":"Approve your proof","text":"We clean up the image by hand and email you a preview. Ask for changes or approve it. If we don't hear back in 48 hours, we go ahead as shown so gifts arrive on time."}),
 ("step",{"time":"Then","title":"Engraved and gift-boxed","text":"We engrave and polish it, then pack it in a gift box with a blank card and ship it with tracking."})]
COMPARE=[("row",{"feature":"Price","us":"$79–$99","col_2":"$84–$110","col_3":"$35–$75"}),
 ("row",{"feature":"Proof before engraving","us":"Always","col_2":"Varies","col_3":"Varies"}),
 ("row",{"feature":"Metal","us":"925 silver or vermeil (2.5 µm 18k gold)","col_2":"Varies by brand","col_3":"Varies; often plated"}),
 ("row",{"feature":"Gift box and card","us":"Included","col_2":"Varies","col_3":"Varies"}),
 ("row",{"feature":"Remake if it doesn't match the proof","us":"Free","col_2":"Varies","col_3":"Varies"})]
COMPARE_FOOT="<p>Prices from brand and marketplace listings as reported in December 2026: premium personalised brands include GLDN (birth flower disk $84), Uncommon Goods ($85–$95) and Made by Mary (handwriting necklace $110); marketplace makers on Etsy list from about $35 to $75. Prices change, so check current listings.</p>"
FAQ=[("item",{"question":"How do I send the handwriting?","answer":"<p>Upload a photo or scan on the product page when you order. If you don't have it to hand, order anyway and reply to your confirmation email with it.</p>"}),
 ("item",{"question":"What handwriting works best?","answer":"<p>Dark ink on plain paper, photographed in daylight without flash. We can usually work from old cards, letters and signatures, even faded ones. If an image won't engrave cleanly, we'll tell you before anything is made.</p>"}),
 ("item",{"question":"Will I see it before you engrave?","answer":"<p>Yes. We email a proof within one business day. Nothing is engraved until you approve it. If we don't hear back in 48 hours, we go ahead as shown so your gift arrives on time.</p>"}),
 ("item",{"question":"What is gold vermeil?","answer":"<p>Sterling silver coated with at least 2.5 microns of 18k gold. That is the standard the US Federal Trade Commission sets for the word \"vermeil\", and it is much thicker than ordinary gold plating.</p>"}),
 ("item",{"question":"How long will it take?","answer":"<p>Each piece is made after you approve your proof. Estimated delivery dates are shown at checkout, and we email tracking as soon as it ships.</p>"}),
 ("item",{"question":"Will it tarnish?","answer":"<p>Sterling silver can darken over time; a soft polishing cloth brings it back. Take any piece off for swimming, showering and perfume, and keep it in its box when you're not wearing it.</p>"}),
 ("item",{"question":"Can I return a personalised piece?","answer":"<p>Because each piece is made for one person, personalised pieces are final sale. If the engraving doesn't match the proof you approved, or the piece arrives with a defect, we remake it free. Details are in our <a href=\"/pages/returns\">returns policy</a>.</p>"})]
FAQ_MORE=FAQ+[("item",{"question":"Can you engrave a signature?","answer":"<p>Yes. A signature from a card, letter or document works well. Send a clear photo and we'll crop it.</p>"}),
 ("item",{"question":"Can I add something on the back?","answer":"<p>Yes, up to 20 characters on the Handwriting Necklace: a name, a date or a few words. On the Birth Flower Necklace, the back holds the names.</p>"}),
 ("item",{"question":"Do you ship everywhere in the US?","answer":"<p>Yes, to all 50 states, with free standard shipping.</p>"}),
 ("item",{"question":"Is there a warranty?","answer":"<p>Yes: 12 months against defects in materials and workmanship. If something fails, email us and we'll repair, remake or refund it.</p>"})]
REFILL_POINTS=[("point",{"text":"Up to four birth-month flowers"}),("point",{"text":"Names engraved on the back"}),("point",{"text":"Sterling $69–$79 · vermeil $89–$99"}),("point",{"text":"One hand-drawn set of twelve flowers"})]
PROMISE_POINTS=[("point",{"label":"Proof first","text":"Nothing is engraved until you approve it."}),("point",{"label":"Free remake","text":"If it doesn't match your approved proof, or arrives faulty."}),("point",{"label":"Free","text":"Standard shipping on every US order."}),("point",{"label":"Honest metals","text":"925 silver and true vermeil, stated plainly."})]
SPEC_ROWS=[("row",{"label":"Metals","value":"925 sterling silver · 18k gold vermeil"}),("row",{"label":"Vermeil","value":"At least 2.5 µm of 18k gold over sterling silver"}),("row",{"label":"Pendant","value":"Slim bar or small disc"}),("row",{"label":"Chain","value":"Fine chain in matching metal, adjustable"}),("row",{"label":"Engraving","value":"Fibre laser, from their own handwriting"}),("row",{"label":"Back","value":"Optional, up to 20 characters"}),("row",{"label":"Arrives in","value":"Gift box with a blank card"})]
SPEC_NOTE="<p>Every piece is stamped 925. Final dimensions are confirmed on the product page before launch.</p>"
CTA_LINK="/products/handwriting-necklace"
index=tmpl([
 ("hero",sec("ar-hero",{"layout":"overlay","image":PH(5207627),"image_mobile":PH(10660565),"overlay":55,"eyebrow":"The Handwriting Necklace","heading":"Keep their words <em>close.</em>","text":"<p>A note, a signature, a \"love you\" in their own hand, engraved on sterling silver or 18k gold vermeil. You approve a proof before we engrave.</p>","spec":"Their real handwriting | 925 silver or vermeil | Proof before engraving","button_label":"Create yours","button_link":CTA_LINK,"button_label_2":"How it works","button_link_2":"#how","color_scheme":"scheme-3"},[])),
 ("story",sec("ar-story",{"anchor":"story","image":PH(6830860),"reverse":False,"eyebrow":"Why handwriting","heading":"The most personal thing a person leaves behind.","text":"<p>The way she crossed her t's. The loop in his signature. A birthday card, a lunchbox note, the last line of a letter.</p><p>We engrave it exactly as they wrote it, so you can carry it with you.</p>","button_label":"Create yours","button_link":CTA_LINK,"color_scheme":"scheme-1"})),
 ("how",sec("ar-steps",{"anchor":"how","eyebrow":"How it works","heading":"Three steps, one proof.","text":"<p>You see it before we make it.</p>","color_scheme":"scheme-2"},STEPS)),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The piece","heading":"Made to be worn every day.","text":LAYERS_TEXT,"diagram_label":"Diagram of the necklace's four parts: handwriting, engraving, pendant, chain","color_scheme":"scheme-1"},STAGES)),
 ("specs",sec("ar-specs",{"anchor":"specs","image":PH(13292955),"product":HEAD,"eyebrow":"Specifications","heading":"Every detail, stated.","text":"<p>Real metals, described plainly.</p>","note":SPEC_NOTE,"color_scheme":"scheme-2"},SPEC_ROWS)),
 ("flower",sec("ar-refill",{"anchor":"birth-flower","image":PH(13292666),"eyebrow":"Also made to order","heading":"Her garden, on one disc.","text":"<p>One flower for each person she carries with her. Up to four birth-month flowers, with their names on the back.</p>","product":CART,"button_label":"Create hers","color_scheme":"scheme-1"},REFILL_POINTS)),
 ("compare",sec("ar-compare",{"anchor":"compare","eyebrow":"In context","heading":"How Enerzen compares","text":"<p>Reported prices, side by side.</p>","feature_label":"","label_us":"Enerzen","label_2":"Premium personalised brands","label_3":"Marketplace makers","footnote":COMPARE_FOOT,"color_scheme":"scheme-3"},COMPARE)),
 ("reviews",sec("ar-reviews",{"anchor":"reviews","eyebrow":"Reviews","heading":"In their words","empty_text":"<p>Enerzen is new, so there are no reviews yet. When verified buyers review their order, their words will appear here, unedited.</p>","color_scheme":"scheme-2"},[])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","text":"<p>More in the <a href=\"/pages/questions\">full FAQ</a>.</p>","open_first":False,"schema_markup":True,"color_scheme":"scheme-1"},FAQ)),
 ("promise",sec("ar-promise",{"anchor":"promise","eyebrow":"Our promise","heading":"Made right, or made again.","text":"<p>If your piece doesn't match the proof you approved, or arrives with a defect, we remake it free.</p>","product":HEAD,"button_label":"Create yours","color_scheme":"scheme-3"},PROMISE_POINTS)),
])
BUY={"show_dynamic_checkout":False,"skip_cart":False,"uppercase_text":False,"enable_custom_color":False,"custom_color":"#ECE7DF","margin_top":0,"margin_bottom":0,"alignment":"center"}
ICONS={"layout":"vertical","icon_size":"small","icon_1":"truck","heading_1":"Complimentary US shipping","icon_2":"check_mark","heading_2":"Proof before engraving","icon_3":"heart","heading_3":"Free remake if we get it wrong","margin_top":18,"margin_bottom":0}
SHIP_TAB=("collapsible_tab",{"heading":"Shipping & returns","icon":"truck","content":"<p>Free standard shipping to all 50 states, with tracking. Estimated delivery dates are shown at checkout.</p><p>Personalised pieces are final sale. If the engraving doesn't match your approved proof, or the piece is faulty, we remake it free.</p>","page":"returns"})
CARE_TAB=("collapsible_tab",{"heading":"Care","icon":"leaf","content":"<p>Take it off for swimming, showering and perfume. Store it in its box. A soft polishing cloth brings sterling silver back if it darkens; wipe vermeil gently with a dry cloth.</p>"})
main_blocks=[
 ("text",{"text":"Personalised keepsake necklace","text_style":"uppercase"}),
 ("title",{"text_size":"h1","title_alignment":"left","uppercase_title":False,"margin_top":0,"margin_bottom":3}),
 ("price",{}),
 ("text",{"text":"Their real handwriting, laser-engraved on sterling silver or 18k gold vermeil. We email a proof first.","text_style":"body"}),
 ("variant_picker",{"picker_type":"button"}),
 ("custom_liquid",{"custom_liquid":HW_INPUT}),
 ("buy_buttons",BUY),
 ("icon-with-text",ICONS),
 ("description",{}),
 ("collapsible_tab",{"heading":"Materials","icon":"star","content":"<p><strong>Sterling silver:</strong> 925 silver, stamped 925<br/><strong>18k gold vermeil:</strong> at least 2.5 microns of 18k gold over sterling silver<br/><strong>Chain:</strong> matching metal, adjustable</p>"}),
 ("collapsible_tab",{"heading":"How it works","icon":"clipboard","content":"<p>1. Send a photo of their handwriting.<br/>2. Approve the proof we email you within one business day.<br/>3. We engrave, polish and gift-box it.</p>"}),
 SHIP_TAB, CARE_TAB,
]
product=tmpl([
 ("main",sec("main-product",{"enable_sticky_info":True,"display_variant_image_first":True,"disable_prepend":False,"media_size":"medium","constrain_to_viewport":True,"media_fit":"cover","gallery_layout":"thumbnail_slider","media_position":"left","image_zoom":"lightbox","hide_variants":True,"desktop_thumbnails_count":5,"video_player":"play_btn","enable_video_looping":False,"autoplay_videos_pause_btn":True,"play_btn_color_scheme":"background-2","mobile_thumbnails":"show","mobile_media_corner_radius":0,"mobile_spacing":True,"mobile_preview_media":True,"mobile_thumbnails_count":5,"mobile_pagination":"dots_under","hide_arrows":False,"dots_color_scheme":"inverse","trust_badge_position":"top-right","trust_badge_size":"small","mobile_padding_top":0,"mobile_padding_bottom":20,"desktop_padding_top":40,"desktop_padding_bottom":56},main_blocks)),
 ("story",sec("ar-story",{"anchor":"story","image":PH(15967440),"reverse":True,"eyebrow":"Why handwriting","heading":"Exactly as they wrote it.","text":"<p>We don't use a font. We trace their own letters by hand, so the piece looks like them, not like a template.</p>","color_scheme":"scheme-2"})),
 ("how",sec("ar-steps",{"anchor":"how","eyebrow":"How it works","heading":"Three steps, one proof.","color_scheme":"scheme-1"},STEPS)),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The piece","heading":"Made to be worn every day.","text":LAYERS_TEXT,"diagram_label":"Diagram of the necklace's four parts","color_scheme":"scheme-2"},STAGES)),
 ("specs",sec("ar-specs",{"anchor":"specs","image":PH(4595723),"eyebrow":"Specifications","heading":"Every detail, stated.","note":SPEC_NOTE,"color_scheme":"scheme-1"},SPEC_ROWS)),
 ("flower",sec("ar-refill",{"anchor":"birth-flower","image":PH(13292666),"eyebrow":"Also made to order","heading":"Her garden, on one disc.","product":CART,"button_label":"Create hers","color_scheme":"scheme-2"},REFILL_POINTS)),
 ("reviews",sec("ar-reviews",{"anchor":"reviews","eyebrow":"Reviews","heading":"In their words","empty_text":"<p>Enerzen is new, so there are no reviews yet. When verified buyers review their order, their words will appear here, unedited.</p>","color_scheme":"scheme-1"},[])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","open_first":True,"schema_markup":False,"color_scheme":"scheme-2"},FAQ)),
])
about=tmpl([
 ("story",sec("ar-story",{"anchor":"story","image":PH(19869445),"reverse":True,"eyebrow":"Our story","heading":"Keep what can't be replaced.","text":"<p>Enerzen makes keepsake jewellery from the things people leave behind: their handwriting, their names, the months they were born. Every piece is made to order, every proof is approved before we engrave, and every metal is described exactly as it is.</p>","button_label":"How it works","button_link":"/#how","color_scheme":"scheme-2"})),
 ("main",sec("main-page",{"padding_top":56,"padding_bottom":56})),
 ("promise",sec("ar-promise",{"anchor":"promise","eyebrow":"Our promise","heading":"Made right, or made again.","text":"<p>If it doesn't match your approved proof, we remake it free.</p>","product":HEAD,"button_label":"Create yours","color_scheme":"scheme-3"},PROMISE_POINTS)),
])
faqpage=tmpl([
 ("main",sec("main-page",{"padding_top":56,"padding_bottom":0})),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Everything else.","open_first":True,"schema_markup":True,"color_scheme":"scheme-1"},FAQ_MORE)),
])
contact=tmpl([
 ("main",sec("main-page",{"padding_top":56,"padding_bottom":0})),
 ("form",sec("contact-form",{"heading":"","heading_size":"h2","button_full_width":False,"color_scheme":"scheme-1","padding_top":24,"padding_bottom":72})),
])
header_group={"name":"t:sections.header.name","type":"header","sections":{
 "announcement-bar":{"type":"announcement-bar","blocks":{"announcement_1":{"type":"announcement","settings":{"text":"Complimentary US shipping · A proof before every engraving","link":""}}},"block_order":["announcement_1"],"settings":{"color_scheme":"scheme-3"}},
 "header":{"type":"header","settings":{"sticky_header_type":"on-scroll-up","show_line_separator":False,"color_scheme":"scheme-1","logo_link":"/","logo_position":"top-center","menu":"ar-main","menu_type_desktop":"dropdown","highlight_active_link":False,"highlighted_link_color_scheme":"scheme-1","mobile_menu_title":"Menu","secondary_menu":"","menu_color_scheme":"scheme-1","mobile_logo_position":"center","display_search":False,"margin_bottom":0,"padding_top":16,"padding_bottom":16}}},
 "order":["announcement-bar","header"]}
footer_group={"name":"t:sections.footer.name","type":"footer","sections":{
 "footer":sec("ar-footer",{"brand_name":"Enerzen","logo":"shopify://shop_images/enerzen-wordmark-ivory.png","logo_width":180,"text":"<p>Keepsakes, considered.</p>","show_newsletter":True,"newsletter_label":"New pieces and the occasional letter","newsletter_button":"Subscribe","legal_line":"","show_payment":True,"color_scheme":"scheme-3"},
   [("menu",{"heading":"Shop","menu":"ar-footer-shop"}),("menu",{"heading":"Help","menu":"ar-footer-help"}),("menu",{"heading":"Policies","menu":"ar-footer-legal"})])},
 "order":["footer"]}
out={"templates/index.json":index,"templates/product.json":product,"templates/page.ar-about.json":about,"templates/page.ar-faq.json":faqpage,"templates/page.contact.json":contact,"sections/header-group.json":header_group,"sections/footer-group.json":footer_group}
for fn,d in out.items():
    os.makedirs(os.path.dirname(fn),exist_ok=True)
    open(fn,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
upl=[{"filename":fn,"body":{"type":"TEXT","value":json.dumps(d,ensure_ascii=False,indent=1)}} for fn,d in out.items()]
json.dump(upl,open('/tmp/claude-0/s/373362942237/scratchpad/tmpl_upload.json','w'),ensure_ascii=False)
print({fn:len(json.dumps(d)) for fn,d in out.items()})


refill_blocks=[
 ("text",{"text":"Personalised family necklace","text_style":"uppercase"}),
 ("title",{"text_size":"h1","title_alignment":"left","uppercase_title":False,"margin_top":0,"margin_bottom":3}),
 ("price",{}),
 ("text",{"text":"Up to four birth-month flowers on one disc, with their names on the back. Sterling silver or 18k gold vermeil.","text_style":"body"}),
 ("variant_picker",{"picker_type":"button"}),
 ("custom_liquid",{"custom_liquid":BF_INPUT}),
 ("buy_buttons",BUY),
 ("icon-with-text",ICONS),
 ("description",{}),
 ("collapsible_tab",{"heading":"The twelve flowers","icon":"leaf","content":"<p>January carnation · February violet · March daffodil · April daisy · May lily of the valley · June rose · July larkspur · August poppy · September aster · October marigold · November chrysanthemum · December narcissus</p>"}),
 SHIP_TAB, CARE_TAB,
]
refill=tmpl([
 ("main",sec("main-product",product["sections"]["main"]["settings"],refill_blocks)),
 ("how",sec("ar-steps",{"anchor":"how","eyebrow":"How it works","heading":"Choose, approve, wear.","color_scheme":"scheme-2"},[("step",{"time":"When you order","title":"Choose the months","text":"List the birth months in the order you'd like them, and the names for the back."}),STEPS[1],STEPS[2]])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","open_first":True,"schema_markup":False,"color_scheme":"scheme-1"},[FAQ[2],FAQ[3],FAQ[4],FAQ[6]])),
])
open('templates/product.refill.json','w').write(json.dumps(refill,ensure_ascii=False,indent=1))
