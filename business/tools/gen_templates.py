import json, os
HEAD='contour-sleep-mask'; CART='silk-mask-cover'
IMG=lambda n: f'shopify://shop_images/enerzen-{n}.jpg'
# Placeholder stock photos (Pexels licence, by Kaboompics / Pexels contributors) until real product photos exist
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

STAGES=[("stage",{"name":"Mulberry silk face","short":"Silk","material":"22 momme mulberry silk, removable","text":"The only part that touches your skin. It zips off to wash, and swaps for another colour."}),
 ("stage",{"name":"Sculpted shell","short":"Shell","material":"Molded foam, deep eye wells","text":"Two wells sit around your eyes, not on them, so you can blink freely and keep your lashes as they are."}),
 ("stage",{"name":"Soft nose bridge","short":"Bridge","material":"Shaped foam, silk covered","text":"Closes the gap where most masks let light in, without pressing on the bridge of your nose."}),
 ("stage",{"name":"Wide strap","short":"Strap","material":"Silk-covered slider, no Velcro","text":"Sits above the ears and adjusts once, at the back. Nothing to catch your hair."})]
LAYERS_TEXT="<p>Four parts, from your skin to the strap. Each one is there for a reason.</p>"
STEPS=[("step",{"time":"Once","title":"Set the strap","text":"Slide the buckle at the back until the mask rests lightly. It should stay put without pulling."}),
 ("step",{"time":"Every night","title":"Settle the wells","text":"Lie back, centre the wells over your eyes and press the bridge onto your nose. Blink: your lashes should move freely."}),
 ("step",{"time":"Once a week","title":"Wash the cover","text":"Unzip the silk face, wash it cold by hand or in a mesh bag, and dry it flat. Zip it back on in seconds."})]
COMPARE=[("row",{"feature":"Price","us":"$59","col_2":"$75–$85","col_3":"$5–$20"}),
 ("row",{"feature":"Pressure on eyes","us":"None: contoured wells","col_2":"None: contoured cups","col_3":"Often flat against the eyes"}),
 ("row",{"feature":"Silk face","us":"22 momme mulberry, removable","col_2":"Some models","col_3":"Rarely real silk"}),
 ("row",{"feature":"Washable cover","us":"Zips off","col_2":"Varies","col_3":"Varies"}),
 ("row",{"feature":"Kit with spare cover and weighted eye pillow","us":"$89","col_2":"Sold separately","col_3":"Not offered"})]
COMPARE_FOOT="<p>Price ranges from brand and retailer listings as reported in December 2026: premium contoured masks include Manta Sleep (PRO $85, SILK $75); marketplace masks range from about $5 to $20 at Walmart and Amazon. Prices change, so check current prices.</p>"
FAQ=[("item",{"question":"Will it press on my eyes or lashes?","answer":"<p>No. The shell has two deep wells that sit around your eyes, not on them, so you can blink freely. Lash extensions stay as they are.</p>"}),
 ("item",{"question":"Does it block all the light?","answer":"<p>It is designed for full dark, with a soft bridge that seals at the nose. Every face is different, so you have 30 nights to try it at home.</p>"}),
 ("item",{"question":"Can I sleep on my side?","answer":"<p>Yes. The shell is shaped to stay low at the temples, and the wide strap sits above the ears.</p>"}),
 ("item",{"question":"How do I wash it?","answer":"<p>Unzip the silk cover and wash it cold, by hand or in a mesh bag on a delicate cycle. Dry it flat. Wipe the shell with a damp cloth when needed.</p>"}),
 ("item",{"question":"What is in the Sleep Ritual Kit?","answer":"<p>The mask, a spare silk cover, a weighted silk eye pillow and a silk travel pouch, in a gift box. It is $89.</p>"}),
 ("item",{"question":"Is it real silk?","answer":"<p>The face is 22 momme mulberry silk. The fibre content of every part is printed on the sewn-in label.</p>"}),
 ("item",{"question":"What if it doesn't suit me?","answer":"<p>Return it within 30 days of delivery for a refund of what you paid, even if you've slept in it. Details are in our <a href=\"/pages/returns\">returns policy</a>.</p>"})]
FAQ_MORE=FAQ+[("item",{"question":"Mist, Onyx or Sand: what's the difference?","answer":"<p>Only the colour of the silk. Same shell, same strap, same price.</p>"}),
 ("item",{"question":"Will it help me sleep?","answer":"<p>We don't make sleep or health claims. It makes the room dark and the mask comfortable; the rest is up to you.</p>"}),
 ("item",{"question":"Do you ship everywhere in the US?","answer":"<p>Yes, to all 50 states, with free standard shipping.</p>"}),
 ("item",{"question":"Is there a warranty?","answer":"<p>Yes: 12 months against defects in materials and workmanship. If something fails, email us and we'll replace or refund it.</p>"})]
REFILL_POINTS=[("point",{"text":"One cover $24 · two for $42"}),("point",{"text":"Zips on and off in seconds"}),("point",{"text":"Mist, Onyx and Sand"}),("point",{"text":"Hand wash, or a mesh bag on delicate"})]
PROMISE_POINTS=[("point",{"label":"30 nights","text":"Return it within 30 days of delivery, even if you've slept in it."}),("point",{"label":"Free","text":"Standard shipping on every US order."}),("point",{"label":"12 months","text":"Warranty against defects."}),("point",{"label":"No hype","text":"We sell dark and comfort, never cures."})]
SPEC_ROWS=[("row",{"label":"Face","value":"22 momme mulberry silk, removable cover"}),("row",{"label":"Shell","value":"Molded foam, deep contoured eye wells"}),("row",{"label":"Light","value":"Full blackout, soft nose bridge"}),("row",{"label":"Strap","value":"Wide, adjustable, silk-covered slider"}),("row",{"label":"Weight","value":"About 60 g"}),("row",{"label":"Colours","value":"Mist · Onyx · Sand"}),("row",{"label":"Care","value":"Cover: cold hand wash or mesh bag, dry flat"})]
SPEC_NOTE="<p>Fibre content and care instructions are on the sewn-in label of every mask.</p>"
index=tmpl([
 ("hero",sec("ar-hero",{"layout":"overlay","image":PH(6541091),"image_mobile":PH(6541087),"overlay":60,"eyebrow":"The Contour Sleep Mask","heading":"The dark, <em>refined.</em>","text":"<p>A contoured mask with a mulberry silk face that never touches your eyes. Full dark, no pressure, and a strap that stays where you put it.</p>","spec":"No pressure on the eyes | 22 momme silk | 30-night trial","button_label":"Discover the mask","button_link":"/products/contour-sleep-mask","button_label_2":"The anatomy","button_link_2":"#inside","color_scheme":"scheme-3"},[])),
 ("story",sec("ar-story",{"anchor":"design","image":PH(6541163),"reverse":False,"eyebrow":"Considered design","heading":"Shaped around your eyes, not on them.","text":"<p>Most masks press flat against your eyes. Ours is built around them: two deep wells under a mulberry silk face, so you can blink, keep your lashes and wake without creases.</p><p>Soft at the temples, quiet on the pillow, in Mist, Onyx or Sand.</p>","button_label":"Explore the mask","button_link":"/products/contour-sleep-mask","color_scheme":"scheme-1"})),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The anatomy","heading":"Four parts, nothing extra.","text":LAYERS_TEXT,"diagram_label":"Diagram of the mask's four parts, from the skin outward: silk face, sculpted shell, nose bridge, strap","color_scheme":"scheme-2"},STAGES)),
 ("specs",sec("ar-specs",{"anchor":"specs","image":PH(6604845),"product":HEAD,"eyebrow":"Specifications","heading":"Every detail, stated.","text":"<p>No vague promises. Here is exactly what you are buying.</p>","note":SPEC_NOTE,"color_scheme":"scheme-1"},SPEC_ROWS)),
 ("ritual",sec("ar-steps",{"anchor":"ritual","eyebrow":"The ritual","heading":"Three small habits.","text":"<p>Set it once, settle it nightly, refresh it weekly.</p>","color_scheme":"scheme-2"},STEPS)),
 ("compare",sec("ar-compare",{"anchor":"compare","eyebrow":"In context","heading":"How Enerzen compares","text":"<p>Reported prices, side by side.</p>","feature_label":"","label_us":"Enerzen","label_2":"Premium contoured masks","label_3":"Marketplace masks","footnote":COMPARE_FOOT,"color_scheme":"scheme-3"},COMPARE)),
 ("covers",sec("ar-refill",{"anchor":"covers","image":PH(6541176),"eyebrow":"Silk covers","heading":"One to wear, one to wash.","text":"<p>The silk face zips off, so a fresh one is always ready. Keep a spare, or change the colour with the season.</p>","product":CART,"button_label":"Shop covers","color_scheme":"scheme-1"},REFILL_POINTS)),
 ("reviews",sec("ar-reviews",{"anchor":"reviews","eyebrow":"Reviews","heading":"In their words","empty_text":"<p>Enerzen is new, so there are no reviews yet. When verified buyers review their order, their words will appear here, unedited.</p>","color_scheme":"scheme-2"},[])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","text":"<p>More in the <a href=\"/pages/questions\">full FAQ</a>.</p>","open_first":False,"schema_markup":True,"color_scheme":"scheme-1"},FAQ)),
 ("promise",sec("ar-promise",{"anchor":"promise","eyebrow":"Our promise","heading":"Thirty nights to decide.","text":"<p>If it is not for you, send it back. That is the whole policy.</p>","product":HEAD,"button_label":"Discover the mask","color_scheme":"scheme-3"},PROMISE_POINTS)),
])

main_blocks=[
 ("text",{"text":"Contoured silk sleep mask","text_style":"uppercase"}),
 ("title",{"text_size":"h1","title_alignment":"left","uppercase_title":False,"margin_top":0,"margin_bottom":3}),
 ("price",{}),
 ("text",{"text":"Deep eye wells under a removable mulberry silk face. Full dark, no pressure on your eyes or lashes, and a strap with no Velcro.","text_style":"body"}),
 ("variant_picker",{"picker_type":"button"}),
 ("buy_buttons",{"show_dynamic_checkout":True,"skip_cart":False,"uppercase_text":False,"enable_custom_color":False,"custom_color":"#ECE7DF","margin_top":0,"margin_bottom":0,"alignment":"center"}),
 ("icon-with-text",{"layout":"vertical","icon_size":"small","icon_1":"truck","heading_1":"Complimentary US shipping","icon_2":"return","heading_2":"30-night trial","icon_3":"check_mark","heading_3":"12-month warranty","margin_top":18,"margin_bottom":0}),
 ("description",{}),
 ("collapsible_tab",{"heading":"Specifications","icon":"ruler","content":"<p><strong>Face:</strong> 22 momme mulberry silk, removable zip cover<br/><strong>Shell:</strong> molded foam with deep contoured eye wells<br/><strong>Strap:</strong> wide, adjustable, silk-covered slider<br/><strong>Weight:</strong> about 60 g<br/><strong>Colours:</strong> Mist, Onyx, Sand</p>"}),
 ("collapsible_tab",{"heading":"The Sleep Ritual Kit","icon":"box","content":"<p>The mask, a spare silk cover, a weighted silk eye pillow and a silk travel pouch, in a gift box. $89.</p>"}),
 ("collapsible_tab",{"heading":"Shipping & returns","icon":"truck","content":"<p>Free standard shipping to all 50 states.</p><p>Return it within 30 days of delivery, even if you've slept in it.</p>","page":"returns"}),
 ("collapsible_tab",{"heading":"Care","icon":"leaf","content":"<p>Unzip the silk cover and wash it cold, by hand or in a mesh bag on a delicate cycle. Dry flat, away from direct sun. Wipe the shell with a damp cloth.</p>"}),
]
product=tmpl([
 ("main",sec("main-product",{"enable_sticky_info":True,"display_variant_image_first":True,"disable_prepend":False,"media_size":"medium","constrain_to_viewport":True,"media_fit":"cover","gallery_layout":"thumbnail_slider","media_position":"left","image_zoom":"lightbox","hide_variants":True,"desktop_thumbnails_count":5,"video_player":"play_btn","enable_video_looping":False,"autoplay_videos_pause_btn":True,"play_btn_color_scheme":"background-2","mobile_thumbnails":"show","mobile_media_corner_radius":0,"mobile_spacing":True,"mobile_preview_media":True,"mobile_thumbnails_count":5,"mobile_pagination":"dots_under","hide_arrows":False,"dots_color_scheme":"inverse","trust_badge_position":"top-right","trust_badge_size":"small","mobile_padding_top":0,"mobile_padding_bottom":20,"desktop_padding_top":40,"desktop_padding_bottom":56},main_blocks)),
 ("story",sec("ar-story",{"anchor":"design","image":PH(6541082),"reverse":True,"eyebrow":"Considered design","heading":"Shaped around your eyes, not on them.","text":"<p>Two deep wells sit around your eyes under a mulberry silk face, so you can blink freely and wake without creases.</p>","color_scheme":"scheme-2"})),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The anatomy","heading":"Four parts, nothing extra.","text":LAYERS_TEXT,"diagram_label":"Diagram of the mask's four parts, from the skin outward","color_scheme":"scheme-1"},STAGES)),
 ("specs",sec("ar-specs",{"anchor":"specs","image":PH(6541168),"eyebrow":"Specifications","heading":"Every detail, stated.","note":SPEC_NOTE,"color_scheme":"scheme-2"},SPEC_ROWS)),
 ("ritual",sec("ar-steps",{"anchor":"ritual","eyebrow":"The ritual","heading":"Three small habits.","color_scheme":"scheme-1"},STEPS)),
 ("covers",sec("ar-refill",{"anchor":"covers","image":PH(6541176),"eyebrow":"Silk covers","heading":"One to wear, one to wash.","product":CART,"button_label":"Shop covers","color_scheme":"scheme-2"},REFILL_POINTS)),
 ("compare",sec("ar-compare",{"anchor":"compare","eyebrow":"In context","heading":"How Enerzen compares","feature_label":"Feature","label_us":"Enerzen","label_2":"Premium contoured masks","label_3":"Marketplace masks","footnote":COMPARE_FOOT,"color_scheme":"scheme-3"},COMPARE)),
 ("reviews",sec("ar-reviews",{"anchor":"reviews","eyebrow":"Reviews","heading":"In their words","empty_text":"<p>Enerzen is new, so there are no reviews yet. When verified buyers review their order, their words will appear here, unedited.</p>","color_scheme":"scheme-1"},[])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","open_first":True,"schema_markup":False,"color_scheme":"scheme-2"},FAQ)),
])
about=tmpl([
 ("story",sec("ar-story",{"anchor":"story","image":PH(6541080),"reverse":True,"eyebrow":"Our story","heading":"One object, done properly.","text":"<p>Enerzen makes one thing: a sleep mask that takes the dark seriously, and the silk covers that keep it fresh. Materials come first, every claim is one we can back up, and we will never tell you a mask cures anything.</p>","button_label":"The anatomy","button_link":"/#inside","color_scheme":"scheme-2"})),
 ("main",sec("main-page",{"padding_top":56,"padding_bottom":56})),
 ("promise",sec("ar-promise",{"anchor":"promise","eyebrow":"Our promise","heading":"Thirty nights to decide.","text":"<p>If it is not for you, send it back.</p>","product":HEAD,"button_label":"Shop the mask","color_scheme":"scheme-3"},PROMISE_POINTS)),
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
 "announcement-bar":{"type":"announcement-bar","blocks":{"announcement_1":{"type":"announcement","settings":{"text":"Complimentary US shipping · 30-day returns","link":""}}},"block_order":["announcement_1"],"settings":{"color_scheme":"scheme-3"}},
 "header":{"type":"header","settings":{"sticky_header_type":"on-scroll-up","show_line_separator":False,"color_scheme":"scheme-1","logo_link":"/","logo_position":"top-center","menu":"ar-main","menu_type_desktop":"dropdown","highlight_active_link":False,"highlighted_link_color_scheme":"scheme-1","mobile_menu_title":"Menu","secondary_menu":"","menu_color_scheme":"scheme-1","mobile_logo_position":"center","display_search":False,"margin_bottom":0,"padding_top":16,"padding_bottom":16}}},
 "order":["announcement-bar","header"]}
footer_group={"name":"t:sections.footer.name","type":"footer","sections":{
 "footer":sec("ar-footer",{"brand_name":"Enerzen","logo":"shopify://shop_images/enerzen-wordmark-ivory.png","logo_width":180,"text":"<p>The sleep mask, considered.</p>","show_newsletter":True,"newsletter_label":"New colours and the occasional letter","newsletter_button":"Subscribe","legal_line":"","show_payment":True,"color_scheme":"scheme-3"},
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
 ("text",{"text":"For The Contour Sleep Mask","text_style":"uppercase"}),
 ("title",{"text_size":"h1","title_alignment":"left","uppercase_title":False,"margin_top":0,"margin_bottom":3}),
 ("price",{}),
 ("text",{"text":"The same mulberry silk face that comes on the mask. Zips on in seconds; keep one on and one in the wash.","text_style":"body"}),
 ("variant_picker",{"picker_type":"button"}),
 ("buy_buttons",{"show_dynamic_checkout":True,"skip_cart":False,"uppercase_text":False,"enable_custom_color":False,"custom_color":"#ECE7DF","margin_top":0,"margin_bottom":0,"alignment":"center"}),
 ("icon-with-text",{"layout":"vertical","icon_size":"small","icon_1":"truck","heading_1":"Complimentary US shipping","icon_2":"map_pin","heading_2":"Ships to all 50 states","icon_3":"return","heading_3":"Unopened returns, 30 days","margin_top":18,"margin_bottom":0}),
 ("description",{}),
 ("collapsible_tab",{"heading":"Compatibility","icon":"check_mark","content":"<p>Fits The Contour Sleep Mask by Enerzen, every colour. It isn't designed for other masks.</p>"}),
]
refill=tmpl([
 ("main",sec("main-product",product["sections"]["main"]["settings"],refill_blocks)),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The anatomy","heading":"Four parts, nothing extra.","text":LAYERS_TEXT,"diagram_label":"Diagram of the mask's four parts, from the skin outward","color_scheme":"scheme-2"},STAGES)),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Cover questions.","open_first":True,"schema_markup":False,"color_scheme":"scheme-1"},[FAQ[3],FAQ[5],FAQ_MORE[7]])),
])
open('templates/product.refill.json','w').write(json.dumps(refill,ensure_ascii=False,indent=1))
