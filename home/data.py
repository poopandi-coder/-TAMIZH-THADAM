"""
Simple data for the website (no database needed).

To add a tourist place to a district, add it to that district's "places" list:
    {"name": "Place name", "image": "https://... or /static/image/yourpic.jpg"}
"""

DISTRICTS = [
    {
        "name": 'Ariyalur',
        "slug": 'ariyalur',
        "image": 'https://images.openai.com/static-rsc-4/e9lksa8TGPomoN2bLY9J6nINaui0oWmQdfpdWqjkV-h4G754wsfqTzMJbLTmm8RBF0w4p7s83-Zipi6eaNnceGLdmblOwJnut11NPZ_yfJ5OZTcHKZIkpTnroWtUt6-J5VnuPhvjGY0uvYkqX0sZRKs6Z1bDWlRp2kA28OKRldNStM_FPAkN7ynVWQrYk2ME?purpose=fullsize',
        "places": [
            {
                "name": 'Gangaikonda Cholapuram',
                "image": 'https://images.openai.com/static-rsc-4/t-PfGAXXNIsXB5tcQYCudmlLweh2Et8v-FJvIe6vDYeTcDZUF4hC0DO2_8rXi7Obk5RV7TfNS01Ybm0vaPzH4k-gpgYNHMtIzIl3IaURf7nBIdEzUWBL7v2AYUPPftdlCMYwaMHtDbbAmldRX6lYetk6fKTvPK5ZqCzAeuRQi0k?purpose=inline',
            },
        ],
    },
    {
        "name": 'Chengalpattu',
        "slug": 'chengalpattu',
        "image": 'https://images.openai.com/static-rsc-4/XMnXxmVcWP2YyaQfyx2y_8K4wM5nPan-mjEDwJ4Pyud08e1WLjefr4IPZne6cnevUy2R3y6K42y-HKpPWyeRDE90JY5LaieSMSftoJwiafYcjD78Rr9BVBJNhlndOZHjKOcUG8Cywy4xSlFdhWm3u2viHOU21VLha_XDfTJPY7Bj7EVv1Bm9R0myDtQmsMuI?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Chennai',
        "slug": 'chennai',
        "image": 'https://images.openai.com/static-rsc-4/R1_RjkLM0xqzJEtgIN-8705_xxszd_rE0pUHvs0xLZiNpZuJZBTER5ozI3Ls2ynoVetW0fpi_vD2QQfKcllsulM6_2_sTX_dOb8D_W3Una5vjLZ82VsyEbj1aTeHA4yNh_uJVJhL775pf8dHlVHDq7TTs8zInTgydXZMbS6mCXw?purpose=inline',
        "places": [],
    },
    {
        "name": 'Coimbatore',
        "slug": 'coimbatore',
        "image": 'https://images.openai.com/static-rsc-4/9js7T6kUI3PnAjnq8FtOji-U8wJ32G3yw8NulekcdmA3pdAQ88KUeuX7JZ6YS1zO1FkvKySfedYLaaEjnqe8N-xmeQUsDne8W2RiZ_IRVJOgIEIwcVKePX0Bm5FwF1at05EXlWBAtn1PVJ6hq0YQEiumGZTkJ8bPu0KkY7e1JqI?purpose=inline',
        "places": [],
    },
    {
        "name": 'Cuddalore',
        "slug": 'cuddalore',
        "image": 'https://images.openai.com/static-rsc-4/BiseMKzfLBTCN_Hsirj3G-jV2Ua_kepTnwmJrxb0fkxzXQQZuLiMgXmDGfBCnpPI1c49eOxUrXI6k1UzvqiWmvlvLGFStegNbQYJPL0bSG5DY1N2VbNDiWYY3wTjb_f4FBYJ8HxWBRJBp5CJnCtp1Y8DeNlZb6NjOzlcyAMY65w?purpose=inline',
        "places": [],
    },
    {
        "name": 'Dharmapuri',
        "slug": 'dharmapuri',
        "image": 'https://images.openai.com/static-rsc-4/_DCrD49VJ0W_bYu6XVxC2uvGPmTe2hvzC3vKXtd1B692uHzYak8G6wIFxBnQ2Pwlvfd0kp5AXQz9WQsJnOVKhGj2_r6Lqam7BbhI9wVmWGiBEnBJjiH-XQ7rXOwUJGKPJc0Kk0Tk5csBAsLMVGl6FC_Kt6Bpy_arkSfGD6aPTWTyMbVFhZQ4ZIWe1xoTZkcG?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Dindigul',
        "slug": 'dindigul',
        "image": 'https://images.openai.com/static-rsc-4/7ijg46r14P3rwBpRJjwcLKIK5YNzmG9pl8Vd7gRaNgLnKUQD3lEfRnj4I-kRrBua178k4NPFICq2qOD0hIasl7BOt3OswzF1o2ekMbGPBJbEzJ0k6lRx5xFKGsz0pRPccAi8JTtk_xXWRps6btQvkeEwD1S4gZhZHkzLcwoxGEci0mqfJScVxuH-gXfhbqeB?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Erode',
        "slug": 'erode',
        "image": 'https://images.openai.com/static-rsc-4/mbYLNIBXSuQWgeRePgWvFWePEYhXOXI71z2fexhCOJb3pOXWRzQLONvYM-0Ep0fYofYpYmQlI0zO_4Kio8e9KO3bxw_qKhcr3Umzx1GO7izoOVWZydFGnp2Ny7MMzjOsyxg7nhIT6IWlji_vpslK4bpXsvAnx7FV2_TFNJn6r-Q?purpose=inline',
        "places": [],
    },
    {
        "name": 'Kallakurichi',
        "slug": 'kallakurichi',
        "image": 'https://images.openai.com/static-rsc-4/3vtPFMRV3nmLUO-X8NQWsICzBKl8b4-uwJVXJDOtc30Oh4CZEAcQt-Ao6sU0YRSGfWJtV39lGSQIWfIt4XbGkGM_HeASSAg-McpWvUcZSfPcuII_GRO4tAyWx8QTVhn0EMgrkO63WGTFcvkgP7xnlSLh6RXiWqfwyz2eQUI4hs4?purpose=inline',
        "places": [],
    },
    {
        "name": 'Kancheepuram',
        "slug": 'kancheepuram',
        "image": 'https://images.openai.com/static-rsc-4/tnLVyUqRR1JE5bnta6rsG4jQD6evSemCUznmar2H0YlLTsSd_J_T5jCX9xzGr2PRTvycLmHWM3lE08GfBBcwckUWJ9KCMZPDC1t13oSOA_HXQTx7NnTqRqbYZQxZaZmP5MvpxVrj1cdSphKhZ7oSRkbZysvM9fUcLfNw7xt3X4_1Sev6dW7ixW2U2fjZoH91?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Karur',
        "slug": 'karur',
        "image": 'https://images.openai.com/static-rsc-4/Izg9gFIgIbYNsTP5u8mRpzLIjE402QA2HJoD1na4muK-eR4s4U0H4tZ7gtiT-xWMOitI2XHtiiIqFtiW4g08tsVTS0Hm88tSfXGn-avWQlTGDXtcNblsvY_NSYcaJD6OBfAaOl_75ltmUSothdPXDGZoER5x_hduzkJVSrb_qepAxMzIQRi44VK0qc96x_oL?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Krishnagiri',
        "slug": 'krishnagiri',
        "image": 'https://images.openai.com/static-rsc-4/npYHMvSkgeZZNDgBffshgHJ7QtIFvW8gn-ZEq2u69LQHJDa0eThTB98bxh4k_uodlXWf7qwBpkoEr0Y_YH5tEP4EzQCOufy4vxaVc9KS3IgAe7_EmJbyuMDnTgg1Kzr1sOsslHMpfXjbuGnb7dyvyKBupW3cxmqNDNZWgEL0Sp_CCIlgwwojhxdVjpGne7Wi?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Madurai',
        "slug": 'madurai',
        "image": 'https://images.openai.com/static-rsc-4/upX8a74ISLqwIuS9AI2kimDSgMQ9x_keC0fYh2B1tvxrmSqLjSIIhaafrvyuZXR-rHU79xi1nB0etgiKwZ1yDlRwnOVNo8G3hkxYmgNAFXSbsJgYbVUZp7ZYpj4zrFuZWCehfcBi8h77472V1G6Ggb0AyA64-LBpQUbqzkGVsEuGUNYyuvh_cYZgeadkno3Y?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Mayiladuthurai',
        "slug": 'mayiladuthurai',
        "image": 'https://images.openai.com/static-rsc-4/apYuotoyBptMBPWhQgkTLgoERKvGNdzak9m5sWPIaUIpf3u9EYaSo4VcAlXEVatoyfqp7fvG95fehJuMkhXwnC8dFihCyE3lGm0wBsx8nPrqvWtynzUWZm0SpA-eyXBA3gOx84GOddBg3UCrT2hd8AEuXjk_IOsgO2dLZ_hhJUw6aqGQZAVeXuQeoRNriPXD?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Nagapattinam',
        "slug": 'nagapattinam',
        "image": 'https://images.openai.com/static-rsc-4/MZclKW8Fft8zIHL9Eu8sqYF-xvxPoMTZeZKJYQn1L-EG9adUhZTGLuWMkG2YruzFviZMopCAlyyLs7BljrWWE8dbzqS064d2IrkFnxSeuf3Saz7QXNrfHzsi2usSmeambzdQSIJ3WUbEwGghx9xF0KeO9fWzGPJC2zG9FudsmFT6XLDOLnzPlR0WWD8Z6DMt?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Kanyakumari',
        "slug": 'kanyakumari',
        "image": 'https://images.openai.com/static-rsc-4/qpFJuVfuvT8GZPPWBZW10oSGAZhIrCcc4cZ3nxIsLkrf-dFVOE3KACEgAmfX5ftlcbXmkfkAKtZFkp29iXZo5LamAdpHpC7_stvoFHv50mo4BiPACrRQThsDzlze_hm8NrmSoMrJNhsdakkp_kYfoG_BnsAhHm6u8Fd9HD3HvTwhYULipzSTTZqAufn2R9tm?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Namakkal',
        "slug": 'namakkal',
        "image": 'https://images.openai.com/static-rsc-4/2I4jAjlg0pVH5ZxObds8ZDZkJqOKtx5kbpNPPjqgZSBmfC7ID7HG0Z71MF-GUFd2ESjmyot3S_fDQ_55FiEuQ12Occ0qvPsO2Wnum2AC2ZoWe6fGPSIXuy_FZRtLIU9plcq3tvIJSnLEsdLJN7FH_xdnpSCMIPaWH6mH7l6WPWOxtpRK4p6Lnp7G2YGEwO4y?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Perambalur',
        "slug": 'perambalur',
        "image": 'https://images.openai.com/static-rsc-4/7DjU3M38ViqzRHcYYudhufAZBVlSCCxfLJ9df7Fw944-5rKrtFJhDdcysx9HtmNQ8-V4tfSocfHvw6YGnYKswMuiMMGvyzL7wepxSnAR8A_S4YSYHc-9mvSgKEIWsfxfJyJrxiLIRq40vMqokAu8A_rmp8kR2VhxE7okY6Ls5xuzA8bvwC5hXmBjisOCxW9b?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Pudukkottai',
        "slug": 'pudukkottai',
        "image": 'https://images.openai.com/static-rsc-4/_N_LHU1jgWMboNM9h0aw5u0l44dzJSq020FQ0ZGnqNB7OVGyPrJrOHwjS5bKmN_w2V6CcBCGH1UjRoxGsYWI7U57pI9_b73Ln-tTkkU2Z12wG0pph4n375JFmuDp1rxZMJSFdxsjBetGJB3myLdFkznziZbQksMjKxXCvMDkVptRxr_fOFnUbPA-ESZoL2gS?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Ramanathapuram',
        "slug": 'ramanathapuram',
        "image": 'https://images.openai.com/static-rsc-4/Sjjb6JQMF0DYvMXkY0GZwoQCwkk9XTkjbCtV3dM2zJ2MFvp7kc0wGsigzIjEHuhfWWSeCzqsC_r9forueUQL31xmeXlZs235j-_bQVMErZPQ8zgCh5WpUFHY2JQ-cwOigJbABwh1oH8GVybzSo-BVkGK8GdXn1OZ4VCzdGUccUURaDJ8hVJTN0u2MO4AGDae?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Ranipet',
        "slug": 'ranipet',
        "image": 'https://images.openai.com/static-rsc-4/RyE4MOClfbW0JgrYObh2PDfSx-cBmYGgBeiCv0OmvLMfiYv2NdAzSQ3hBznkjtC1RLw6hevynfQhGTEXJwnywauZiarMxyZ5MZTkVAyF7MbpeIHxMSoVJtwbY-Oyw-QcqbQE3m0jXIXwMD03BbAqFh6Hbqt1M74kTLEQ7qmHDQTzCbskEMJNWQ06cmjX1om9?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Salem',
        "slug": 'salem',
        "image": 'https://images.openai.com/static-rsc-4/UQiGYjENLosA9evr4UWiGitUFzmPbQqr_SV_MeYfAJkWJvnn2Q9VEDC0pQ5W00h0DJRP2ej1ZlaSocJnf8FCtOACb3VpBwM-YkO4Oa0tD-eU0JwxkJhCM7301MLNLqxQvW4UyXXNINZNn92K_v6vJzodoEKx-LOV9qXbmh2epkPcCQpdB_NiLX9J6GtFnPR-?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Sivaganga',
        "slug": 'sivaganga',
        "image": 'https://images.openai.com/static-rsc-4/QGjZAywHDjc0gxJUoVd8y9xFVlOLmfPOez4gpW77XELDun5ZuVNPFzlIDNTcn0P-ZPA3HMyIu37kRtqWqO8B5Q4XT_9smuoJfSlCabKJOxksCLlAVIVY44mKlkljM_390W1eO5LFeqdarFkfSmNlSgaa-zpbX4Ri4_ZqbPcFjSE?purpose=inline',
        "places": [],
    },
    {
        "name": 'Tenkasi',
        "slug": 'tenkasi',
        "image": 'https://images.openai.com/static-rsc-4/EjTz1XjAMP56DZi9LnMIWdcgSjnSdD1cWjXpMNimSDuDhQMMeQ2RPuzmf-bk6XHW6xM4Y2HEpdWBCV8fdlIdw1IEi0NdjJx6bPMtxOTuxcDaXBx6A1GpccsfzPcxxUk2X3hiNIy4zQGqWGNraJp91rKGqI3FPadvw7MJ895LCa9Ocx-omb_SPt7GCW1_tSHy?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Thanjavur',
        "slug": 'thanjavur',
        "image": 'https://images.openai.com/static-rsc-4/yff3W2PqwZQP39d5-z4W1XsWK2Dj0xD8yeoqOoz63f4XEPPN75mImF6cNam1cNBu6r0vweAtGv60Pim5rTOKCW1JwRU5WjXf6CjrD7S9_6X0vHFkL70cgtvhy5MjaOZ_0RX-NKSm2uNoObXRL_K7HBDVSFCmVtb9MI9fKmTQ9to?purpose=inline',
        "places": [],
    },
    {
        "name": 'Theni',
        "slug": 'theni',
        "image": 'https://images.openai.com/static-rsc-4/QQYoaYH0VrJvGZjp4VI7xlfGlHWqEG4F7G5jtxRe0PZk6zszbLSfu1hlUnZQI_H7nCmN6IfVrjZ04JGgfqcR_KeUhFbrWjrd9m2RgdoJ_Ijz6GJrd_zOO4hmkwBgx8PjXXBa0dJJiiXLR2dB7EL6DOzAYoVnlL1MadU1VyLBvW-NkPBbVIAsCwcVzDfcMtu_?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Tiruvallur',
        "slug": 'tiruvallur',
        "image": 'https://images.openai.com/static-rsc-4/vqQsUguyCZ7OvTi4BHKZCRKegEmTXBm9uPwZ3eS0hIfYvj3pmWb5AIrII6aHPCbhfxYalQ1juUY1s9npjxsS-LJQFVYEdryOrQtJ6OqBqauS3AwTH2pqfrjvhjoZ45xQ48UDHMNbiB7_ZfTLXsayMp3qkPprI3Kj8R4jjT9dLzGErPsv1LQedXBn8MNUlxm-?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Tiruvarur',
        "slug": 'tiruvarur',
        "image": 'https://images.openai.com/static-rsc-4/vtyFAxTGbSA0EZaXH17Q9Jd5VZyDfsu6KJ40H8IQzCmT1HjWWo4bsmZH4FGCmVPLjvnnqIkut7cl2kGI0EnOZDuSdEBs2n85Egqv1plPgVU55mgImO9822BaT7LmW1_RG8OAU8PA1hvkc6TCcO1E8vwb3m2LAGY4jYv_EoB2wz90selQsuMosx-WnuHVcTjO?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Thoothukudi',
        "slug": 'thoothukudi',
        "image": 'https://images.openai.com/static-rsc-4/ISLqsrCML4gxDcyzCBzbVj8i6e0BfZMOIXuG_bhg68SqJ-11-dYtlK_ZxBsmv80NDmduTPwDMRp-Kp_UKtrJ59bsUFNFG6WFeYQYv0hUHxGCt59E52ZyID89flbBozXyYedgbbWpzSUoOr4jKyxsD0kSQGzeTlLe-BXZZOSfDlmfJ0xAgZQQkue1NFtOF2_9?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Tiruchirappalli',
        "slug": 'tiruchirappalli',
        "image": 'https://images.openai.com/static-rsc-4/zpSVBGTEOejVqufJ7jDmseFDwwr3Fuoe3Hjtx89J7Rd45ahWb3-w8xakL8gl9dfPEBDWqAxim7XQDLcE6aAMHIopVEnWSlYcKfqoEETvQlEgkMPowNdPGlFzuzaDYu4ilaxylcymw5MdugsyVvUEIo5yK_EzvaLkTm0QARN9kljrWpAo_KPTuxJASG-LXm2W?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Tirunelveli',
        "slug": 'tirunelveli',
        "image": 'https://images.openai.com/static-rsc-4/t6ilhff6hwiGK39OOn8E4T1ETnA4XxZ0vGXV7r_Je8UNCK-e-BP3V-z1Gcs5lmmq5PDHzTEXC77HjI5kfbChCdpA_qu0pz93WsgFSw-J9aJ0k2_wAZuaIxByKhNKQgIV_sgz0ac_amx4IeBBxZlRUxUIF_VefwFOsTFSog5VzGo-UENxGNXiiRt7glhzSHO0?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Tirupathur',
        "slug": 'tirupathur',
        "image": 'https://images.openai.com/static-rsc-4/cF1OI9D-826OPJZxikEXq0-9MhftJTS3LLkhwERtWyk57SOvoDxui3jXs4F0_kt1qxS2_cETvVATuiRJnqOMEZuNLeMi47EpZ_F9iwLSQhlnwsXlwzH_S3LQvpkNZVnyMOvMYiMZM8yWVs_9eYNlHLZLA760W1TQWrSq58KyweROS_LghgkhuI9rLphDHDm1?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Tiruppur',
        "slug": 'tiruppur',
        "image": 'https://images.openai.com/static-rsc-4/zP1jZoSloG6ZnlohMJOjFPKO_OOHx27e97wBfpzlAoHIatwx60bWcL8XrUi822RrKeF6tX3zYs9j5gFYiSmhDOk1xjUqL59RSHvgE3Ll7T87LKZ6ARX_u1gbgX-24u_bnadiLDIHidStr2d7kFJofsq_9UG66jONB0dgZdOep78?purpose=inline',
        "places": [],
    },
    {
        "name": 'Tiruvannamalai',
        "slug": 'tiruvannamalai',
        "image": 'https://images.openai.com/static-rsc-4/D0MtSPLiwbp5hqZbsprya0HzicSufI50HNQMWPWvROGM9sumvGL__4DFOSorqFF0pv-Zi508bAHc9QQMHEeaqYDuitbkfqvfy3RYqZebPbLa4d1qSVYaZDB1WjwJ-tWX9LY3sbu_gT3vGse7Q6pyqlOEhTCybki3JIkpb1Ysx2I?purpose=inline',
        "places": [],
    },
    {
        "name": 'Nilgiris',
        "slug": 'nilgiris',
        "image": 'https://images.openai.com/static-rsc-4/yof4AvpIGnPQiUwrhXgh2jpTMJcRKxBp7Plr4Dm4Q1S4e1bLdyq8TmofITMfS5M6fzchzwqlHlykjnPRDqOJlmdYKeFXPd4WDBn6fyxU0kSMgwBbpNULJFZsY3h729CT9NqIM8Rax01sZqilii27q6fZQDUpMjiUmZ3zQ-LYv8dcFeQ20-N8KHBmZHYb-Zwr?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Vellore',
        "slug": 'vellore',
        "image": 'https://images.openai.com/static-rsc-4/aU8tjkzX5_S6nLzBgnquJqH_F_7vOuWmW_fHKaisaX-9nlYu_U3sDZaB3JH3u5oTVqST_-0m8vs5xmvw3WNsis_Ecqe6-pnbts0W8YcLff9WRh6uK9q0AH7_PJBd9sppMr6T224FCFm6YGXphhO-LKzKdA6y9DE9fFGyz7l0jbb3whwii31bTptxzn-DcCKS?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Viluppuram',
        "slug": 'viluppuram',
        "image": 'https://images.openai.com/static-rsc-4/15h74jkLLvoZQuyo640cW1B7E9YVwovDY2saDi4dWCzXbJA4HKIW31o3PKAyIfAW9AFU6w2wJv_sv7R3q9HgPJseN3GW_EsMv2snlAIVlyoOZoLPWhcK6UVdZz8QtVumjwCHO6fuYlqK2-h8tN9C18_7ggqG_EA7HCYmjhZFonIWfluLaoAB14R7miGLu-Sn?purpose=fullsize',
        "places": [],
    },
    {
        "name": 'Virudhunagar',
        "slug": 'virudhunagar',
        "image": 'https://images.openai.com/static-rsc-4/BTnNQiRid6ZVGtoItnh6EoSZHXvfry50yRr0WP3Tvwj0idIOmhgGJeQnWNDDtAzGmKGUZDiHFoUus0HmMUdiRv-wpBLoWzcghtf0kVn8kpjZQFpaeHrp_JtrA6vIowyJ8NmbBEh4CgMFuGgVQfCaJSp5NXL94TpIBTxsi8GyX7vkp64lzCQZ29oz2vprd8Xn?purpose=fullsize',
        "places": [],
    },
]

# Beach page: (district name, number of beaches)
BEACH_DISTRICTS = [
    ('Tiruvallur', 2),
    ('Chennai', 6),
    ('Chengalpattu', 6),
    ('Villuppuram', 2),
    ('Cuddalore', 4),
    ('Mayiladuthurai', 2),
    ('Nagapattinam', 5),
    ('Thiruvarur', 1),
    ('Thanjavur', 1),
    ('Pudukkottai', 2),
    ('Ramanathapuram', 5),
    ('Thoothukudi', 4),
    ('Tirunelveli', 3),
    ('Kanyakumari', 6),
]
