"""Videos shown on the site.

id: the part of the Google Drive link after /file/d/, or the file name (without
    .mp4) for a video stored in public/videos/
local: True for a video stored in public/videos/
wide: True for 16:9 videos, False for vertical ones
thumb: True when static/thumbs/<id>.webp exists
"""

VIDEOS = [
    {'id': 'dr-ferdaouss-01', 'title': "Dr. Ferdaouss — L'implant dentaire", 'category': 'UGC', 'wide': False, 'thumb': True, 'local': True},
    {'id': 'dr-ferdaouss-05', 'title': 'Dr. Ferdaouss — Dental Solutions', 'category': 'UGC', 'wide': False, 'thumb': True, 'local': True},
    {'id': '1Bxb4g8Jfgx-YTfI4DiZONMXiLQiZT9uX', 'title': 'Elfin Smartwatch', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1yIJDM2-JCsWYUG-7kBEeE9KNqs6xt3qa', 'title': 'Dar Lfla7 — EP 2', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1XrPbnjBlzIRboODLVMaq5MuDLm0GKk2p', 'title': 'Mon Visa', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1GsQawv_6TBvQSb7FWkRKVU7MbICzB7Ku', 'title': 'Kieslect Adjustable Earbuds', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1qjXQ-cFIF-hzsEwXlT5BOKYI7hkKMGC5', 'title': 'Atlantique', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1Be_fJ99sra-Dv9b2Wo8yUUFUJXo9LnLa', 'title': 'RiverSong Ray 30 S', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1HbrEt9ODcglQwLFT-m9X5-vwUqV-0Up4', 'title': 'Luxe', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1QhL0Y9FQ41L7aiOoYi3r082cbBLsYH4x', 'title': 'Delivzone', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1q3hyX8V_uidTrJgfSGjCQhoN5aTww1qf', 'title': 'Dar Lfla7 — EP 7', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1DftrOIADfK1Vqvtt7nUVs8xfqNFasLHE', 'title': 'Moxom', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1_IWD8IAum4pQjTDQp14t4oqEDAUFv3Ns', 'title': 'RiverSong Glow', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1XyeGymiVaax29UfoJH38WuH-_eBk9K6W', 'title': 'JAD', 'category': 'UGC', 'wide': False, 'thumb': True},
    {'id': '1Z9ATJwnsNiyRSThThVpJpRy5FYsSNYx3', 'title': 'IFRA', 'category': 'EVENT', 'wide': False, 'thumb': True},
    {'id': '1ZB8ORlEyiC4qK1W19YFzM8WB8A2wapwi', 'title': 'TSG', 'category': 'EVENT', 'wide': True, 'thumb': True},
    {'id': '1-uuN63TGb2i8lMu8zA79mM1U_9NFXSiB', 'title': "Les Enfants de l'Ovale — Casa", 'category': 'EVENT', 'wide': False, 'thumb': True},
    {'id': '1r-VIbBA-XjhQzJrlMNb36gkjnlnGs8-e', 'title': 'Nahid Omri', 'category': 'EVENT', 'wide': False, 'thumb': True},
    {'id': '1lGEgrUidMGB7pYmW8hrks22lSIZCOAbC', 'title': "Les Enfants de l'Ovale — Maroc", 'category': 'EVENT', 'wide': True, 'thumb': True},
    {'id': '1LSwFFymMWXAdSjS2DftClpCowpzaek_4', 'title': 'ENCG Settat', 'category': 'EVENT', 'wide': True, 'thumb': False},
    {'id': '1IYgSiHE2s3e08khN_lGG81umUQQA_eJ0', 'title': 'Saida Charaf', 'category': 'EVENT', 'wide': False, 'thumb': True},
    {'id': '19MBd-8FeoKCGIM05QCHywOU9J04zzkys', 'title': 'JAD — Event', 'category': 'EVENT', 'wide': False, 'thumb': True},
    {'id': '1gjfPly9Bd57UmG09n7HWWbyL_LSC3QGA', 'title': 'La Durée — 02', 'category': 'RESTAURANT', 'wide': False, 'thumb': True},
    {'id': '1_VGyxNo3Y2ymbLTziI15w5TGAdYiFQch', 'title': 'La Burratina — 02', 'category': 'RESTAURANT', 'wide': False, 'thumb': True},
    {'id': '1-Ehlg99eHTD7iGN3iJW2ZEn5h7yGf1sa', 'title': 'La Burratina — 01', 'category': 'RESTAURANT', 'wide': False, 'thumb': True},
    {'id': '1sgmPhUIgEQ-Y9zIIN8mCscRv_ekeT-sK', 'title': 'La Durée — 01', 'category': 'RESTAURANT', 'wide': False, 'thumb': True},
    {'id': '1pQvRZDlnj46VsNmWEU8sZckgmfFmoPCY', 'title': 'La Durée — 03', 'category': 'RESTAURANT', 'wide': False, 'thumb': True},
    {'id': '19TGtvGr46fdyboBNIEc6-hBnjfD2o5gi', 'title': 'La Burratina — 03', 'category': 'RESTAURANT', 'wide': False, 'thumb': False},
    {'id': '1knTr2wt0QiTySi1QKjSd_ijyQmyU9elT', 'title': 'Honor 600 Lite 5G', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1ZAdiz5mx1xUuwVPzvPgZk3eLPc7rbiqM', 'title': 'Honor X8d Review', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1CQB4mm1uWQIL_uxTg4JIy7qYRUxT4zJN', 'title': 'RiverSong Hercules C6', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1Lp2k84Z2YqWhid7GXip6Zc4YBLmSpUjg', 'title': 'SoundPEATS AirClip', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1IgeM2rz50KSzXs1oNkwLBRrlFikQ3UHm', 'title': '5 Reasons — Honor X8d', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '18hOnCjjQL3QIeQZjLdzTMN0Kp67KJ3uC', 'title': 'Kieslect KR3 Unboxing', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1OohjfU2UtSUQJyxdcAZWj4uiUaQecQne', 'title': 'Honor X9d', 'category': 'TECH', 'wide': False, 'thumb': False},
    {'id': '1fyPI4jYCiL7Ngk3EPsVq5w2BjG3wB-hM', 'title': 'RiverSong Lotus 10', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1QqHAeRnNZ6v50j4VdogCbVebr9U2KrMa', 'title': 'RiverSong Rhythm M6', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1S_7YFrMX4mBEq63O-uaBEo3NuiYX2aVs', 'title': 'Phantom 65SE', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1i8TjL15aur1q96s8kdkHAXiFxUNX1FUE', 'title': 'RiverSong Motive 9 Max', 'category': 'TECH', 'wide': False, 'thumb': True},
    {'id': '1y2IgDE-CNfktLIVUvky9bPVub06kom-o', 'title': 'RiverSong Utopia H5', 'category': 'TECH', 'wide': False, 'thumb': True},
]

# Shown on the home page and on /work, in this order
FEATURED = [
    '1knTr2wt0QiTySi1QKjSd_ijyQmyU9elT',
    '1Bxb4g8Jfgx-YTfI4DiZONMXiLQiZT9uX',
    '1gjfPly9Bd57UmG09n7HWWbyL_LSC3QGA',
    '1Z9ATJwnsNiyRSThThVpJpRy5FYsSNYx3',
    '1yIJDM2-JCsWYUG-7kBEeE9KNqs6xt3qa',
    '1CQB4mm1uWQIL_uxTg4JIy7qYRUxT4zJN',
    '1XrPbnjBlzIRboODLVMaq5MuDLm0GKk2p',
    '1_VGyxNo3Y2ymbLTziI15w5TGAdYiFQch',
]
