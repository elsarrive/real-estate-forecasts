import streamlit as sl
import pandas as pd
from model.model_pip import load_pipeline

##############################################
###### START OF THE STREAMLIT INTERFACE ######
##############################################

def markdown40(text):
    sl.markdown(f"<span style='font-size:40px;text-align:center;'>{text}</span>", unsafe_allow_html=True)
def markdown20(text):
    sl.markdown(f"<span style='font-size:20px;text-align:center;'>{text}</span>", unsafe_allow_html=True)


col1, col2, col3 = sl.columns([1, 12, 1])

with col2:
    sl.markdown("""
    <p style='font-size:40px;text-align:center;'><strong>ImmoEliza</strong>\n</p>
    <h1 style="text-align: center;">Real Estate Price Prediction</h1>
    <p style=text-align:center;>Welcome to this platform for predicting property prices in Belgium.<p>
    <p style=text-align:center;>The data used to train the model is from April 2025. The data you enter aren't saved. </p>
    <p style=text-align:center;><a href="https://github.com/elsarrive/real-estate-forecasts">Github repo</a></p>""", unsafe_allow_html=True)

    # GENERAL INFORMATIONS
    sl.markdown("----")
    sl.subheader('General informations')
    Type = sl.selectbox("Type", ["HOUSE", "APPARTMENT"])

    if Type == 'APPARTMENT': 
        has_lift = sl.checkbox('Has a lift')
        Subtype = sl.selectbox("Subtype", ['APARTMENT', 'FLAT_STUDIO', 'DUPLEX', 'PENTHOUSE','APARTMENT_GROUP', 'GROUND_FLOOR', 'APARTMENT_BLOCK', 
        'MIXED_USE_BUILDING', 'TRIPLEX', 'LOFT','CHALET', 'SERVICE_FLAT', 'KOT', 'BUNGALOW','OTHER_PROPERTY'])

    else: 
        has_lift = False
        Subtype = sl.selectbox("Subtype", ["HOUSE", "TOWN_HOUSE", "VILLA", "CHALET", "BUNGALOW",
        "COUNTRY_COTTAGE", "MANOR_HOUSE", "MANSION", "EXCEPTIONAL_PROPERTY", "CASTLE", "FARMHOUSE", "HOUSE_GROUP", "OTHER_PROPERTY", "PAVILION"])

    BuildingCondition = sl.selectbox("Condition", ['GOOD', 'TO_BE_DONE_UP', 'AS_NEW','JUST_RENOVATED','TO_RENOVATE','TO_RESTORE'])
    BuildingConstructionYear = sl.number_input(label="Construction year", min_value=1850, max_value=2050, value= 2000)
    FacadeCount = sl.number_input(label= "Number of facades", min_value=1, max_value=20)

    # GEOGRAPHICAL INFORMATIONS
    sl.markdown("----")
    sl.subheader("Geographical informations")
    Province = sl.selectbox("Province", ['Brussels', 'Luxembourg', 'Antwerp', 'Flemish Brabant',
        'East Flanders', 'West Flanders', 'Liège', 'Walloon Brabant',
        'Limburg', 'Namur', 'Hainaut'])
    Locality = sl.text_input("Locality")
    Postcode = sl.number_input("Postcode", min_value=0, max_value=10000, value=1040, step=1, format="%d")

    # ROOMS
    sl.markdown("----")
    sl.subheader('Rooms')
    BedroomCount = sl.slider("Bedrooms", min_value=1, max_value=8, value=2)
    BathroomCount = sl.slider("Bathrooms", 1, 5, 2)
    ToiletCount = sl.slider("Toilets", 1, 6, 2)

    c1, c2 = sl.columns(2)
    with c1:
        HasDinningRoom = sl.checkbox('Has a dinning room')
        HasLivingRoom = sl.checkbox('Has a living room')
        HasDressingRoom = sl.checkbox('Has a dressing room')

    with c2:
        HasOffice = sl.checkbox('Has an office')
        HasAttic = sl.checkbox('Has an attic')
        HasBasement = sl.checkbox('Has a basement')

    KitchenType = sl.selectbox('Kitchen type', ['NOT_INSTALLED', 'SEMI_EQUIPPED', 'INSTALLED', 'HYPER_EQUIPPED'])

    # SURFACES
    sl.markdown("----")
    sl.subheader('Surfaces')
    markdown20('Habitable surface')
    HabitableSurface = sl.slider("Habitable surface", 0, 800, 200, step=5)
    markdown20('Land surface')
    LandSurface = sl.slider("Land surface", 0, 2000, 150, step=5)

    # EXTERIOR SPACE
    sl.markdown("----")
    sl.subheader('Exterior space')
    has_terrace = sl.checkbox("Has a terrace")
    if has_terrace:
        terrace_area = sl.slider("Terrace size", 0, 250, 15, step=2)
        sl.write("Selected area :", terrace_area)
    else:
        terrace_area = 0

    has_garden = sl.checkbox("Has a garden")
    if has_garden:
        garden_area = sl.slider("Garden size", 0, 2000, 150, step=5)
        sl.write("Selected area :", garden_area)
    else:
        garden_area = 0

    has_swimming = sl.checkbox('Has a swimmingpool')
    flood_zone = sl.selectbox("There is a kind of flood zone?", ["NON_FLOOD_ZONE", "POSSIBLE_N_CIRCUMSCRIBED_WATERSIDE_ZONE", "CIRCUMSCRIBED_WATERSIDE_ZONE", "POSSIBLE_N_CIRCUMSCRIBED_FLOOD_ZONE", "POSSIBLE_FLOOD_ZONE", "CIRCUMSCRIBED_FLOOD_ZONE", "RECOGNIZED_FLOOD_ZONE", "RECOGNIZED_N_CIRCUMSCRIBED_WATERSIDE_FLOOD_ZONE", "RECOGNIZED_N_CIRCUMSCRIBED_FLOOD_ZONE"])

    # ENERGY
    sl.markdown("----")
    sl.subheader('Energy')
    HasHeatPump = sl.checkbox('Has heat pump')
    HasPhotovoltaicPanels = sl.checkbox('Has photovoltaic panels')
    HasThermicPanels = sl.checkbox('Has thermic panels')
    HasAirConditioning = sl.checkbox('Has air conditionning')
    EpcScore = sl.selectbox('EPC (PEB) score', ["A++", "A+", "A", "B", "C", "D", "E", "F", "G"])
    HeatingType = sl.selectbox('Heating type', ['GAS', 'FUELOIL', 'ELECTRIC', 'PELLET', 'WOOD', 'SOLAR', 'CARBON'])

    # EXTRA
    sl.markdown("----")
    sl.subheader('Extra')
    HasFireplace = sl.checkbox('Has a fire place')
    HasArmoredDoor = sl.checkbox('Has an armored door')
    HasVisiophone = sl.checkbox('Has a visiophone')
    ParkingIndoor = sl.slider(label= 'Parking places indoor', min_value=0, max_value=5)
    ParkingOutdoor = sl.slider(label= 'Parking places outdoor', min_value=0, max_value=3)

    ##############
    # PREDICTION #
    ##############
    sl.markdown("----")
    if sl.button('Prediction'):
        new_house_dict = {
        'Unnamed: 0' : 0, 
        'id' : 0,
        'url' : 'abc',
        'type' : Type,
        'subtype' : Subtype,
        'bedroomCount' : BedroomCount,
        'bathroomCount' : BathroomCount,
        'province' : Province,
        'locality' : Locality,
        'postCode' : Postcode,
        'habitableSurface' : HabitableSurface,
        'roomCount' : 0,
        'monthlyCost' : 0,
        'hasAttic' : HasAttic,
        'hasBasement' : HasBasement,
        'hasDressingRoom' : HasDressingRoom,
        'diningRoomSurface' : 0,
        'hasDiningRoom' : HasDinningRoom,
        'buildingCondition' : BuildingCondition,
        'buildingConstructionYear' : BuildingConstructionYear,
        'facedeCount' : FacadeCount,
        'floorCount' : 0,
        'streetFacadeWidth' : 0,
        'hasLift' : has_lift,
        'floodZoneType' : flood_zone,
        'heatingType' : HeatingType,
        'hasHeatPump' : HasHeatPump,
        'hasPhotovoltaicPanels' : HasPhotovoltaicPanels,
        'hasThermicPanels' : HasThermicPanels,
        'kitchenSurface' : 0,
        'kitchenType' : KitchenType,
        'landSurface' : LandSurface,
        'hasLivingRoom' : HasLivingRoom,
        'livingRoomSurface' : 0,
        'hasBalcony' : 'True', 
        'hasGarden' : has_garden,
        'gardenSurface' : garden_area,
        'gardenOrientation' : "",
        'parkingCountIndoor' : ParkingIndoor,
        'parkingCountOutdoor' : ParkingOutdoor,
        'hasAirConditioning' : HasAirConditioning,
        'hasArmoredDoor' : HasArmoredDoor,
        'hasVisiophone' : HasVisiophone, 
        'hasOffice' : HasOffice,
        'toiletCount' : ToiletCount,
        'hasSwimmingPool' : has_swimming,
        'hasFireplace' : HasFireplace,
        'hasTerrace' : has_terrace,
        'terraceSurface' : terrace_area,
        'terraceOrientation' : '',
        'accessibleDisabledPeople' : False,
        'epcScore' : EpcScore
        }

    ##############################################
    ###### CREATE DATAFRAME + LOADING MODEL ######
    ##############################################
        new_house_df = pd.DataFrame([new_house_dict])

        loaded_pip = load_pipeline(local=False)
        price_prediction = loaded_pip.predict(new_house_df)

        sl.write(f"The price predicted is {price_prediction[0]:,.0f} €          ± 53 000 €".replace(',', ' '))

