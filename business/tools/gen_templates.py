import json, os
HEAD='filtered-shower-head'; CART='replacement-cartridge'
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

STAGES=[("stage",{"name":"Pre-filter screen","short":"Screen","material":"Fine stainless mesh","text":"Catches sediment and grit before the water reaches the media, so the layers below last longer."}),
 ("stage",{"name":"Activated carbon","short":"Carbon","material":"Activated carbon","text":"A porous media widely used in water filters to reduce chlorine taste and odor."}),
 ("stage",{"name":"Redox media","short":"Redox","material":"Copper-zinc granules","text":"Used in shower filters alongside carbon, because it keeps working in hot water."}),
 ("stage",{"name":"Calcium sulfite","short":"Sulfite","material":"Calcium sulfite","text":"Used in shower filters to react with free chlorine in warm water."})]
LAYERS_TEXT="<p>Four stages, stacked in the order the water meets them. You can see them through the window in the handle.</p><p><strong>On numbers:</strong> we'll publish filtration results only from an accredited lab test of this exact cartridge.</p>"
STEPS=[("step",{"time":"About 20 seconds","title":"Unscrew the old head","text":"Turn the old shower head counter-clockwise off the arm. No tools needed for most heads."}),
 ("step",{"time":"About 30 seconds","title":"Wrap and twist on","text":"Wrap the arm thread with the included tape, then hand-tighten the holder and connect the hose."}),
 ("step",{"time":"Every 60–90 days","title":"Swap the cartridge","text":"Unscrew the handle base, drop in a new cartridge, screw it back. Run the water for 30 seconds."})]
COMPARE=[("row",{"feature":"Shower head","us":"$89","col_2":"$129–$169","col_3":"$24–$37"}),
 ("row",{"feature":"Replacement cartridge","us":"$29, or $22.25 each in a 4-pack","col_2":"$29–$49","col_3":"About $19"}),
 ("row",{"feature":"First year (head + 3 refills)","us":"$149 with the Year Kit","col_2":"$184–$257","col_3":"About $94"}),
 ("row",{"feature":"Flow rate stated","us":"1.8 gpm cap, every state","col_2":"Varies; 1.8 gpm on some models","col_3":"Often not stated"}),
 ("row",{"feature":"Filtration claims","us":"Only from an accredited lab report, linked in full","col_2":"Varies: NSF/ANSI 177 claims, private lab tests","col_3":"Rarely documented"}),
 ("row",{"feature":"Subscription required for best price","us":"No","col_2":"Often","col_3":"No"})]
COMPARE_FOOT="<p>Competitor prices observed on brand websites and Amazon in December 2026. Premium: Jolie, Filterbaby, Hello Klean, Canopy, Eskiin, Afina. Marketplace: top-selling Amazon filters, including AquaBliss SF100 ($36.99 + 3 × $18.99 refills). Prices change, so check current prices.</p>"
FAQ=[("item",{"question":"Will it fit my shower?","answer":"<p>It fits the standard 1/2\" shower arm used in most US homes. The head connects to a 59\" hose and an adjustable holder that screws onto your existing arm, hand-tight.</p>"}),
 ("item",{"question":"How often do I replace the cartridge?","answer":"<p>Every 60–90 days for most households. Replace sooner with very hard water or more than two people showering. It takes under a minute.</p>"}),
 ("item",{"question":"Will it lower my water pressure?","answer":"<p>Flow is capped at 1.8 gallons per minute, the limit in California, Colorado and Washington, so one product works in every state. On normal household pressure the spray stays full; if your pressure is already low (under about 40 psi), it will feel softer.</p>"}),
 ("item",{"question":"What does it filter, exactly?","answer":"<p>The cartridge uses media commonly used in shower filters to reduce chlorine. We'll publish percentages only once an accredited lab has tested this exact cartridge. It isn't a water softener and it isn't for drinking water.</p>"}),
 ("item",{"question":"Do you ship to California and Washington?","answer":"<p>Not the shower head yet. Both states require a listing in a state appliance database before sale, and ours is in progress. Replacement cartridges ship to all 50 states.</p>"}),
 ("item",{"question":"Do I have to subscribe to refills?","answer":"<p>No. Buy refills when you need them; the 4-pack is the cheapest per cartridge. If we add a refill plan, it will be optional and you'll be able to cancel online.</p>"}),
 ("item",{"question":"What if I don't like it?","answer":"<p>Return the shower head within 30 days of delivery for a refund of what you paid for it, even if you've installed it. Details are in our <a href=\"/pages/returns\">returns policy</a>.</p>"})]
FAQ_MORE=FAQ+[("item",{"question":"Gunmetal or Chalk: what's the difference?","answer":"<p>Only the finish. Same cartridge, same parts, same price.</p>"}),
 ("item",{"question":"What's in the Year Kit?","answer":"<p>The shower head with one cartridge installed, plus three spare cartridges: about a year at the typical replacement interval. It costs $149, which is $27 less than buying the head and three refills separately.</p>"}),
 ("item",{"question":"How do I dispose of a used cartridge?","answer":"<p>Used cartridges go in household trash.</p>"}),
 ("item",{"question":"Is there a warranty?","answer":"<p>Yes: 12 months against defects in materials and workmanship. If something fails, email us and we'll replace or refund it.</p>"})]
REFILL_POINTS=[("point",{"text":"Single $29 · 2-pack $52 · 4-pack $89"}),("point",{"text":"No subscription needed for the best price"}),("point",{"text":"Swap in under a minute, no tools"}),("point",{"text":"Same four-stage cartridge in every pack"})]
PROMISE_POINTS=[("point",{"label":"30 days","text":"Return the head within 30 days of delivery, even if you've installed it."}),("point",{"label":"Free","text":"Standard shipping on every US order."}),("point",{"label":"12 months","text":"Warranty against defects."}),("point",{"label":"No hype","text":"Filtration numbers only from an accredited lab report."})]

SPEC_ROWS=[("row",{"label":"Connection","value":"Standard 1/2\" US shower arm"}),("row",{"label":"Flow rate","value":"1.8 gpm maximum"}),("row",{"label":"Cartridge","value":"Four stages, visible in the handle"}),("row",{"label":"Cartridge life","value":"60–90 days, typical"}),("row",{"label":"Hose","value":"59 in."}),("row",{"label":"Finishes","value":"Gunmetal · Chalk"}),("row",{"label":"Install","value":"Hand-tight, no tools for most showers"})]
SPEC_NOTE="<p>Filtration figures will appear here only from an accredited lab report of this exact cartridge, published in full.</p>"
index=tmpl([
 ("hero",sec("ar-hero",{"layout":"overlay","image":PH(4194866),"image_mobile":PH(4194864),"overlay":65,"eyebrow":"The Filtered Shower","heading":"The daily ritual, <em>refined.</em>","text":"<p>A handheld shower head with a four-stage cartridge you can see through the handle. Hand-tight install. Refills priced with restraint.</p>","spec":"Hand-tight install | 1.8 gpm | Complimentary US shipping","button_label":"Discover the shower head","button_link":"/products/filtered-shower-head","button_label_2":"Inside the cartridge","button_link_2":"#inside","color_scheme":"scheme-3"},[])),
 ("story",sec("ar-story",{"anchor":"design","image":PH(5240750),"reverse":False,"eyebrow":"Considered design","heading":"Made to be seen, not hidden.","text":"<p>Most filters hide the part that matters. Enerzen sets the cartridge behind a window in the handle, so you can see the four stages the water passes through, and know when it is time for a fresh one.</p><p>Solid in the hand, quiet in the room, finished in gunmetal or chalk.</p>","button_label":"Explore the shower head","button_link":"/products/filtered-shower-head","color_scheme":"scheme-1"})),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The cartridge","heading":"Four stages, in order.","text":LAYERS_TEXT,"diagram_label":"Diagram of the cartridge's four stages, stacked from top to bottom: screen, carbon, redox media, calcium sulfite","color_scheme":"scheme-2"},STAGES)),
 ("specs",sec("ar-specs",{"anchor":"specs","image":PH(4194864),"product":HEAD,"eyebrow":"Specifications","heading":"Every detail, stated.","text":"<p>No vague promises. Here is exactly what you are buying.</p>","note":SPEC_NOTE,"color_scheme":"scheme-1"},SPEC_ROWS)),
 ("install",sec("ar-steps",{"anchor":"install","eyebrow":"Installation","heading":"In place within a minute.","text":"<p>No plumber, and no tools for most showers.</p>","color_scheme":"scheme-2"},STEPS)),
 ("compare",sec("ar-compare",{"anchor":"compare","eyebrow":"In context","heading":"How Enerzen compares","text":"<p>Observed prices, side by side.</p>","feature_label":"","label_us":"Enerzen","label_2":"Premium beauty filters","label_3":"Typical marketplace filters","footnote":COMPARE_FOOT,"color_scheme":"scheme-3"},COMPARE)),
 ("refills",sec("ar-refill",{"anchor":"refills","image":IMG("cartridge-4pack"),"eyebrow":"Refills","heading":"Refills, without the trap.","text":"<p>The cartridge is the part you return for, so it is priced fairly whether you take one or four. No subscription required.</p>","product":CART,"button_label":"Shop refills","color_scheme":"scheme-1"},REFILL_POINTS)),
 ("reviews",sec("ar-reviews",{"anchor":"reviews","eyebrow":"Reviews","heading":"In their words","empty_text":"<p>Enerzen is new, so there are no reviews yet. When verified buyers review their order, their words will appear here, unedited.</p>","color_scheme":"scheme-2"},[])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","text":"<p>More in the <a href=\"/pages/questions\">full FAQ</a>.</p>","open_first":False,"schema_markup":True,"color_scheme":"scheme-1"},FAQ)),
 ("promise",sec("ar-promise",{"anchor":"promise","eyebrow":"Our promise","heading":"Thirty days to decide.","text":"<p>If it is not for you, send it back. That is the whole policy.</p>","product":HEAD,"button_label":"Discover the shower head","color_scheme":"scheme-3"},PROMISE_POINTS)),
])

main_blocks=[
 ("text",{"text":"Four-stage filtered handheld","text_style":"uppercase"}),
 ("title",{"text_size":"h1","title_alignment":"left","uppercase_title":False,"margin_top":0,"margin_bottom":3}),
 ("price",{}),
 ("text",{"text":"A handheld shower head with the cartridge in the handle, where you can see it. Hand-tight install, 1.8 gpm, refills from $22.25.","text_style":"body"}),
 ("variant_picker",{"picker_type":"button"}),
 ("buy_buttons",{"show_dynamic_checkout":True,"skip_cart":False,"uppercase_text":False,"enable_custom_color":False,"custom_color":"#ECE7DF","margin_top":0,"margin_bottom":0,"alignment":"center"}),
 ("icon-with-text",{"layout":"vertical","icon_size":"small","icon_1":"truck","heading_1":"Complimentary US shipping","icon_2":"return","heading_2":"30-day returns","icon_3":"check_mark","heading_3":"12-month warranty","margin_top":18,"margin_bottom":0}),
 ("description",{}),
 ("collapsible_tab",{"heading":"Specifications","icon":"ruler","content":"<p><strong>Connection:</strong> standard 1/2\" (fits most US shower arms)<br/><strong>Flow rate:</strong> 1.8 gpm maximum<br/><strong>Cartridge:</strong> 4 stages: screen, activated carbon, redox media, calcium sulfite<br/><strong>Cartridge life:</strong> 60–90 days typical<br/><strong>In the box:</strong> shower head, 59\" hose, adjustable holder, 1 cartridge (installed), thread tape, spare washer. Year Kit adds 3 cartridges.</p>"}),
 ("collapsible_tab",{"heading":"Shipping & returns","icon":"truck","content":"<p>Free standard shipping on every US order. The shower head can't ship to California or Washington yet (state listing in progress); cartridges ship everywhere.</p><p>Return the head within 30 days of delivery, even if installed.</p>","page":"returns"}),
 ("collapsible_tab",{"heading":"Care","icon":"leaf","content":"<p>Wipe the face with a soft cloth weekly. If nozzles get crusty from hard water, rub them with your thumb while the water runs. Replace the cartridge every 60–90 days.</p>"}),
]
product=tmpl([
 ("main",sec("main-product",{"enable_sticky_info":True,"display_variant_image_first":True,"disable_prepend":False,"media_size":"medium","constrain_to_viewport":True,"media_fit":"contain","gallery_layout":"thumbnail_slider","media_position":"left","image_zoom":"lightbox","hide_variants":True,"desktop_thumbnails_count":5,"video_player":"play_btn","enable_video_looping":False,"autoplay_videos_pause_btn":True,"play_btn_color_scheme":"background-2","mobile_thumbnails":"show","mobile_media_corner_radius":0,"mobile_spacing":True,"mobile_preview_media":True,"mobile_thumbnails_count":5,"mobile_pagination":"dots_under","hide_arrows":False,"dots_color_scheme":"inverse","trust_badge_position":"top-right","trust_badge_size":"small","mobile_padding_top":0,"mobile_padding_bottom":20,"desktop_padding_top":40,"desktop_padding_bottom":56},main_blocks)),
 ("story",sec("ar-story",{"anchor":"design","image":PH(4194865),"reverse":True,"eyebrow":"Considered design","heading":"Made to be seen, not hidden.","text":"<p>The cartridge sits behind a window in the handle, so you can see the four stages the water passes through, and know when it is time for a fresh one.</p>","color_scheme":"scheme-2"})),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The cartridge","heading":"Four stages, in order.","text":LAYERS_TEXT,"diagram_label":"Diagram of the cartridge's four stages, stacked from top to bottom","color_scheme":"scheme-1"},STAGES)),
 ("specs",sec("ar-specs",{"anchor":"specs","image":PH(4194863),"eyebrow":"Specifications","heading":"Every detail, stated.","note":SPEC_NOTE,"color_scheme":"scheme-2"},SPEC_ROWS)),
 ("install",sec("ar-steps",{"anchor":"install","eyebrow":"Installation","heading":"In place within a minute.","color_scheme":"scheme-1"},STEPS)),
 ("refills",sec("ar-refill",{"anchor":"refills","image":IMG("cartridge-4pack"),"eyebrow":"Refills","heading":"Refills, without the trap.","product":CART,"button_label":"Shop refills","color_scheme":"scheme-2"},REFILL_POINTS)),
 ("compare",sec("ar-compare",{"anchor":"compare","eyebrow":"In context","heading":"How Enerzen compares","feature_label":"Feature","label_us":"Enerzen","label_2":"Premium beauty filters","label_3":"Typical marketplace filters","footnote":COMPARE_FOOT,"color_scheme":"scheme-3"},COMPARE)),
 ("reviews",sec("ar-reviews",{"anchor":"reviews","eyebrow":"Reviews","heading":"In their words","empty_text":"<p>Enerzen is new, so there are no reviews yet. When verified buyers review their order, their words will appear here, unedited.</p>","color_scheme":"scheme-1"},[])),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Answered plainly.","open_first":True,"schema_markup":False,"color_scheme":"scheme-2"},FAQ)),
])
about=tmpl([
 ("story",sec("ar-story",{"anchor":"story","image":PH(4194866),"reverse":True,"eyebrow":"Our story","heading":"One object, done properly.","text":"<p>Enerzen makes one thing: a filtered shower head, and the refills that keep it working. The specifications come first, refills are priced with restraint, and filtration numbers will come only from an accredited lab.</p>","button_label":"Inside the cartridge","button_link":"/#inside","color_scheme":"scheme-2"})),
 ("main",sec("main-page",{"padding_top":56,"padding_bottom":56})),
 ("promise",sec("ar-promise",{"anchor":"promise","eyebrow":"Our promise","heading":"Thirty days to decide.","text":"<p>If it is not for you, send it back.</p>","product":HEAD,"button_label":"Shop the shower head","color_scheme":"scheme-3"},PROMISE_POINTS)),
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
 "footer":sec("ar-footer",{"brand_name":"Enerzen","logo":"shopify://shop_images/enerzen-wordmark-ivory.png","logo_width":180,"text":"<p>The filtered shower, considered.</p>","show_newsletter":True,"newsletter_label":"Refill reminders and the occasional letter","newsletter_button":"Subscribe","legal_line":"","show_payment":True,"color_scheme":"scheme-3"},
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
 ("text",{"text":"For The Filtered Shower Head","text_style":"uppercase"}),
 ("title",{"text_size":"h1","title_alignment":"left","uppercase_title":False,"margin_top":0,"margin_bottom":3}),
 ("price",{}),
 ("text",{"text":"The same four-stage cartridge that comes in the head. Swap it every 60–90 days, in under a minute. No subscription needed for the best price.","text_style":"body"}),
 ("variant_picker",{"picker_type":"button"}),
 ("buy_buttons",{"show_dynamic_checkout":True,"skip_cart":False,"uppercase_text":False,"enable_custom_color":False,"custom_color":"#ECE7DF","margin_top":0,"margin_bottom":0,"alignment":"center"}),
 ("icon-with-text",{"layout":"vertical","icon_size":"small","icon_1":"truck","heading_1":"Complimentary US shipping","icon_2":"map_pin","heading_2":"Ships to all 50 states","icon_3":"return","heading_3":"Unopened returns, 30 days","margin_top":18,"margin_bottom":0}),
 ("description",{}),
 ("collapsible_tab",{"heading":"Compatibility","icon":"check_mark","content":"<p>Fits The Filtered Shower Head by Enerzen, both finishes. It isn't designed for other brands' heads.</p>"}),
]
refill=tmpl([
 ("main",sec("main-product",product["sections"]["main"]["settings"],refill_blocks)),
 ("inside",sec("ar-layers",{"anchor":"inside","eyebrow":"The cartridge","heading":"Four stages, in order.","text":LAYERS_TEXT,"diagram_label":"Diagram of the cartridge's four stages, stacked from top to bottom","color_scheme":"scheme-2"},STAGES)),
 ("faq",sec("ar-faq",{"anchor":"faq","eyebrow":"Questions","heading":"Refill questions.","open_first":True,"schema_markup":False,"color_scheme":"scheme-1"},[FAQ[1],FAQ[5],FAQ_MORE[9]])),
])
open('templates/product.refill.json','w').write(json.dumps(refill,ensure_ascii=False,indent=1))
