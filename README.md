# MIDI Keypad

## Overview

A custom MIDI keypad with switches, sliders, rotary encoders, neopixels and capacitive touch keys. You can connect it to a computer music software and make sick beats :) 

I designed this for my Week 3 project of halflife, a 10-week program where you can design and build hardware projects free of cost!


<img width="632" height="541" alt="ab4aeca94699c78421f0c7d0bc614acd8a03c7f592c0d3b72c2567b64fa89f60" src="https://github.com/user-attachments/assets/ccb6ed5f-24a9-478e-8ee5-65911b2b22b9" />

<img width="572" height="536" alt="1bf5ecf33234d2f499b2cd3eaa7dd210c01cd2e08a01619c340245e392bc29f9" src="https://github.com/user-attachments/assets/c3a7a365-4c55-433d-bbf2-4b43e7cb4849" />

## Parts
* Bourns Slide Potentiometers: analog faders
* Kailh Choc Low-Profile Switches!
* SK6812 MINI-E Neopixels: Cool RGB lighting!
* EC11 Rotary Encoders: spinny spinny knob!
* Capacitive Touch Keys!
* Custom keycaps!

## Schematic
<img width="910" height="475" alt="Screenshot 2026-11-30 at 11 25 50 PM" src="https://github.com/user-attachments/assets/9b0c6fef-8e77-46ec-8fec-a0dd2ebbb794" />

### Microcontroller
<img width="462" height="467" alt="Screenshot 2026-11-30 at 11 37 29 PM" src="https://github.com/user-attachments/assets/6ebfafa1-b155-4079-b3fe-dbfa028c0483" />

### Switches
<img width="348" height="465" alt="Screenshot 2026-11-30 at 11 37 48 PM" src="https://github.com/user-attachments/assets/fb24d981-cd4d-4482-af6c-e9e5bc444df9" />

### Rotary Encoders
<img width="389" height="347" alt="Screenshot 2026-11-30 at 11 38 16 PM" src="https://github.com/user-attachments/assets/4e4644c9-1418-4087-a840-d4c2a02812f0" />

### Bourns Slide Potentiometers
<img width="435" height="384" alt="Screenshot 2026-11-30 at 11 38 49 PM" src="https://github.com/user-attachments/assets/8fea17bd-b7ac-41b9-97bc-2c2649847f22" />

### Capacitive Touch Buttons
<img width="300" height="199" alt="Screenshot 2026-11-30 at 11 39 11 PM" src="https://github.com/user-attachments/assets/8b7f44eb-bc9e-4207-9c2c-3704e4fb2fb8" />

### Neopixels
<img width="656" height="240" alt="Screenshot 2026-11-30 at 11 39 34 PM" src="https://github.com/user-attachments/assets/d8f26af5-f116-47e9-bf64-7b69a413a618" />

## Board
<img width="716" height="652" alt="Screenshot 2026-10-25 at 10 43 40 PM" src="https://github.com/user-attachments/assets/f08d073f-bdf1-43c5-9f2d-fb3eb7df5acf" />

*(The small guy in the corner is Toya Aoyagi from Project Sekai. He plays piano.)*

## Custom Keycaps

<img width="772" height="556" alt="Screenshot 2026-10-25 at 10 46 40 PM" src="https://github.com/user-attachments/assets/1ac8fbfb-ef64-4a2a-9be9-04d96e569df5" />

Made with CAD. They're also music themed!

## BOM

| Item                            | Qty | Supplier   | Cost/item | Total Cost | link                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------------------------------|-----|------------|-----------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PCB                             | 1   | JLCPCB     | $11.10    | $11.10     | https://cart.jlcpcb.com/quote?stencilLayer=2&stencilWidth=100&stencilLength=100&stencilCounts=5&plateType=1&spm=Jlcpcb.Homepage.1010                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Waveshare ESP32-S3-Zero         | 1   | AliExpress | $1.73     | $1.73      | https://www.aliexpress.us/item/3256812546916539.html?src=google&snps=y&src=google&albch=shopping&acnt=708-803-3821&isdl=y&slnk=&plac=&mtctp=&albbt=Google_7_shopping&aff_platform=google&aff_short_key=UneMJZVf&gclsrc=aw.ds&albagn=888888&ds_e_adid=&ds_e_matchtype=&ds_e_device=c&ds_e_network=x&ds_e_product_group_id=&ds_e_product_id=en3256812546916539&ds_e_product_merchant_id=5640611728&ds_e_product_country=US&ds_e_product_language=en&ds_e_product_channel=online&ds_e_product_store_id=&ds_url_v=2&albcp=20542171667&albag=&isSmbAutoCall=false&needSmbHouyi=false&gad_source=1&gad_campaignid=18545443176&gbraid=0AAAAAD6I-hEB6dWLblooIA5PgnahOMbmg&gclid=CjwKCAjw0fbWBhBkEiwAwJuQ8d16zJPUf6k7zpfUHVgUOGvAry6US2Azt0_kuRLwZjQwV-wxgqL_6RoCK5QQAvD_BwE&gatewayAdapt=glo2usa |
| Bourns Slide Potentiometers     | 2   | AliExpress | $2.30     | $4.60      | https://www.aliexpress.us/item/3256809700464952.html?spm=a2g0o.productlist.main.11.161a4558EVDQQT&algo_pvid=1d934da7-1327-4768-a0c9-19a97e59dcba&algo_exp_id=1d934da7-1327-4768-a0c9-19a97e59dcba-10&pdp_ext_f=%7B%22order%22%3A%22198%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21USD%212.30%212.30%21%21%2115.28%2115.28%21%402101d9ef17929744528883176e0f0b%2112000050482313783%21sea%21US%218341090660%21ABX%211%210%21n_tag%3A-29910%3Bd%3A87101d9a%3Bm03_new_user%3A-29895&curPageLogUid=QnxnCdxkXP3u&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005009886779704%7C_p_origin_prod%3A                                                                                                                                           |
| Kailh Choc Low-Profile Switches | 1   | AliExpress | $4.36     | $4.36      | https://www.aliexpress.us/item/3256812653947991.html?spm=a2g0o.productlist.main.5.46583c5f4cJJz8&algo_pvid=ebc10692-7dcd-47ba-b681-e56178b7efc4&algo_exp_id=ebc10692-7dcd-47ba-b681-e56178b7efc4-4&pdp_ext_f=%7B%22order%22%3A%2254%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21USD%214.36%211.09%21%21%214.36%211.09%21%402103119c17929747023374751e0eba%2112000059499320560%21sea%21US%218341090660%21ABX%211%210%21n_tag%3A-29910%3Bd%3A87101d9a%3Bm03_new_user%3A-29895%3BpisId%3A5000000218165390&curPageLogUid=EVQYU9kkAF7W&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005012840262743%7C_p_origin_prod%3A                                                                                                                     |
| SK6812 MINI-E Neopixels         | 1   | AliExpress | $11.97    | $11.97     | https://www.aliexpress.us/item/3256805000200413.html?spm=a2g0o.productlist.main.13.4b4d677eCb1Q04&utparam-url=scene%3Asearch%7Cquery_from%3Apc_back_same_best%7Cx_object_id%3A1005005186515165%7C_p_origin_prod%3A&algo_pvid=e608ed36-8626-4c29-a3e0-378040c81751&algo_exp_id=e608ed36-8626-4c29-a3e0-378040c81751&pdp_ext_f=%7B%22order%22%3A%22269%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21USD%2111.97%217.97%21%21%2111.97%217.97%21%402103117b17929748357703751e1084%2112000032026120161%21sea%21US%218341090660%21ABX%211%210%21n_tag%3A-29910%3Bd%3A87101d9a%3Bm03_new_user%3A-29895%3BpisId%3A5000000218165391&gatewayAdapt=4itemAdapt                                                                                                                            |
| 3D Printed Keycaps               | 1   | Local 3D Printing | $5.00     | $5.00      | https://local3dprinting.com/quote/a5eac5c8c8ba773fa208777f8c0ee6c91632d497ccf72ea1                                                                                                                              |
| EC11 Rotary Encoders            | 1   | AliExpress | $1.59     | $1.59      | https://www.aliexpress.us/item/3256807457768762.html?spm=a2g0o.detail.0.0.75d5I4OTI4OTV3&mp=1&pdp_npi=6%40dis%21USD%21USD+1.59%21USD+1.59%21%21USD+1.59%21%21%21%4021030f4a17929798118182921e0d61%2112000041630839430%21ct%21US%218341090660%21%211%210%21&_gl=1*1y8e9g4*_gcl_aw*R0NMLjE3OTI5NzkwMjAuQ2p3S0NBancwZmJXQmhCa0Vpd0F3SnVROFdQVDFIU1EzY2NqUmpMQUg1TjBmLTcxMFBUWjZLTlZMU19RVUtyU1dUR0NodlljUHFILUd4b0NRRklRQXZEX0J3RQ..*_gcl_dc*R0NMLjE3OTI5NzU2NDEuQ2p3S0NBancwZmJXQmhCa0Vpd0F3SnVROGQxNnpKUFVmNms3enBmVUhWZ1VPR3ZBcnk2VVMyQXp0MF9rdVJMd1pqUXdWLXd4Z3FMXzZSb0NLNVFRQXZEX0J3RQ..*_gcl_au*ODkwMzgyODczLjE3OTE3NzUwMzY.*_ga*MTgxNzgzODk1OC4xNzkyOTczNzgy*_ga_VED1YSGNC7*czE3OTI5NzkwMjIkbzIkZzEkdDE3OTI5Nzk4MTEkajYwJGwwJGgw&gatewayAdapt=glo2usa                                |
| Estimated total shipping        |     |            |           | $7.69      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Total                           |     |            |           | $48.04     |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
