import matplotlib.pyplot as plt
# Australia's Housing Shortage Calculation

# # Overall method
# First we will calculate the number of homes physically present in Australia.
# Then we will calculate the number of homes needed to adequately house Australia's population.
# Then we will compare these numbers, to calculate whether we have more or less homes than we need.

# # Step 1: Calculate the number of homes physically present in Australia
# For 1996 to 2021, the number of dwellings is based on the census, as this is the most reliable data source.
# These numbers refer to all physical stock, meaning they include both occupied and unoccupied homes.
# References
# 1996: https://www.ausstats.abs.gov.au/ausstats/free.nsf/0/4B947B813A5993B1CA2572250004945C/$File/20150_1996.pdf (PDF page 41)
# 1996 https://www.abs.gov.au/census/find-census-data/community-profiles/1996/0 (See table B14 of community profiles)
# 2001: https://www.abs.gov.au/census/find-census-data/quickstats/2001/0
# 2001: https://www.abs.gov.au/census/find-census-data/community-profiles/2001/0 (See table B18 of community profiles)
# 2006: https://www.abs.gov.au/census/find-census-data/quickstats/2006/0
# 2011: https://www.abs.gov.au/census/find-census-data/quickstats/2011/0
# 2016: https://www.abs.gov.au/census/find-census-data/quickstats/2016/0
# 2021: https://www.abs.gov.au/census/find-census-data/quickstats/2021/AUS
june_30th_housing_totals = {1996: 7175237 - 98076 - 15146,
                         2001: 7790079 - 94723 - 13127,
                         2006: 8426559 ,
                         2011: 9117033,
                         2016: 9901496,
                         2021: 10852208}

# To calculate the number of homes physically present in Australia at the year ends of 2021, 2022 and 2023 we need to
# use construction and demolition data, as the 2026 census has not yet been held.
# The dwellings completed per quarter are taken from the ABS. These numbers are gross, ie not subtracting demolitions.
# Reference: https://www.abs.gov.au/statistics/industry/building-and-construction/building-activity-australia/latest-release#data-downloads (Table 37)
quarterly_gross_dwellings_completed = {
    "Mar-2021": 39051, "Jun-2021": 47552, "Sep-2021": 45601, "Dec-2021": 46356,
    "Mar-2022": 36951, "Jun-2022": 43896,"Sep-2022": 45389, "Dec-2022": 47694,
    "Mar-2023": 38678, "Jun-2023": 42314, "Sep-2023": 45257, "Dec-2023": 49836
}

# Demolition data for 2021, 2022 and 2023 is not available, however the NHSAC published this for 2024.
# Specifically, they reported 177,000 gross constructions and 155,000 net constructions.
# Therefore, we can calculate the ratio of demolitions to constructions as (177000 - 155000) / 177000
# Reference: https://nhsac.gov.au/sites/nhsac.gov.au/files/2025-05/ar-state-housing-system-2025.pdf (PDF page 13)
demolition_ratio =  (177000 - 155000) / 177000
# We need to know the fraction of homes built that are additional to existing stock, which is calculated by 1 minus the demolition ratio
net_construction_ratio = 1 - demolition_ratio

# Convert quarterly gross dwellings completed data into annual net dwellings completed, aka annual net construction rate
annual_net_construction_rates = {}
annual_net_construction_rates[2021] = sum(list(quarterly_gross_dwellings_completed.values())[:4]) * net_construction_ratio
annual_net_construction_rates[2022] = sum(list(quarterly_gross_dwellings_completed.values())[4:8]) * net_construction_ratio
annual_net_construction_rates[2023] = sum(list(quarterly_gross_dwellings_completed.values())[8:12]) * net_construction_ratio

# Based on these rates, calculate the number dwellings present in Australia at the end of each year
year_end_dwellings = {1996: 7196164, 2001: 7790079, 2006: 8426559, 2011: 9117033, 2016: 9901496, 2021: 10852208}
year_end_dwellings[2021] = june_30th_housing_totals[2021] + annual_net_construction_rates[2021] * 0.4
year_end_dwellings[2022] = year_end_dwellings[2021] + annual_net_construction_rates[2022]
year_end_dwellings[2023] = year_end_dwellings[2022] + annual_net_construction_rates[2023]

# For 2024, the NHSAC published the net construction data, which was 155,000.
# We will use this to calculate the number of homes in Australia at the end of 2024.
# Reference: https://nhsac.gov.au/sites/nhsac.gov.au/files/2025-05/ar-state-housing-system-2025.pdf (PDF page 13)
annual_net_construction_2024 = 155000
year_end_dwellings[2024] = year_end_dwellings[2023] + annual_net_construction_2024 * 0.5

june_30th_housing_totals[2024] = year_end_dwellings[2024]
june_30th_housing_totals[2025] = 11357.5 * 1000

# # Step 2: Calculate the number of homes required to adequately accommodate the people in Australia

# There are several methods to calculate the number of homes required.
# This code will implement several of these methods, and compare the results.

# The basic approach of all methods is to first calculate the number of required households.
# There are several types of households, such as a family with two parents and children living together, a single
# parent with children, or a shared house. Each type of household contains a different number of people.
# As each household occupies one home, this will determine the number of homes required.
# The number of households is calculated based on the age structure of the population, and the propensity of each age
# group to live in each type of household.
# Overall method reference:
# https://www.abs.gov.au/methodologies/household-and-family-projections-australia-methodology/2021-2046

# Therefore, the first step is to define a variable, containing the age structure of the population.
# The below variable contains the number of people in Australia from ages 1 to 100+, in 2024.
# Reference: https://www.abs.gov.au/statistics/people/population/national-state-and-territory-population/latest-release#data-downloads
# Specifically, the table named: Population - Australia: Population at 30 June, by sex and single year of age, Aust. from 1971 onwards
age_distributions = {}

age_distributions[1996] = [254191, 258399, 259111, 260095, 259706, 264238, 264453, 258503, 256814, 256455, 260227,
                           259657, 261092, 262527, 259118, 256579, 252536, 251947, 253262, 257368, 261886, 270960,
                           274857, 284656, 296397, 302101, 283544, 280644, 273593, 269900, 274433, 279228, 291571,
                           296338, 297198, 301949, 294968, 287648, 285818, 279806, 277876, 271859, 273076, 269354,
                           257521, 261802, 257756, 250297, 256217, 262712, 219096, 214834, 206230, 187201, 182591,
                           175625, 169600, 163415, 159655, 155042, 147787, 142003, 140614, 139001, 137591, 144957,
                           138880, 137283, 135695, 131972, 131011, 122081, 120946, 115278, 110845, 105789, 94773,
                           76330, 73872, 70550, 66242, 61426, 58138, 50724, 44542, 38438, 33582, 26293, 22233,
                           18308, 14901, 11703, 9310, 7135, 5393, 4289, 3229, 1868, 1478, 1224, 1521]

age_distributions[2001] = [251320, 253737, 254645, 254321, 259662, 262541, 268858, 269022, 270183, 271919, 273602,
                           271105, 267613, 265669, 266036, 268017, 269050, 266279, 269369, 267271, 265051, 258419,
                           254759, 255240, 256660, 261176, 267455, 277612, 286766, 300799, 311298, 292987, 291106,
                           282390, 279820, 283847, 289728, 299551, 305141, 304765, 306538, 299728, 296809, 289102,
                           277988, 280552, 273877, 267437, 266591, 261788, 263055, 258912, 254071, 255289, 260658,
                           220935, 212314, 202871, 184064, 181795, 173608, 167895, 164210, 157508, 153247, 148511,
                           136522, 133284, 130056, 129525, 134805, 128322, 127782, 124467, 118687, 117029, 109966,
                           101029, 96314, 91510, 86459, 73508, 60345, 55806, 51701, 46043, 42333, 36022, 29892,
                           24881, 20216, 16076, 12651, 9710, 7341, 5403, 4001, 2844, 2157, 1591, 2281]

age_distributions[2006] = [266887, 258624, 256466, 255509, 257052, 261894, 264192, 264864, 264949, 268409, 270658,
                           277198, 276981, 278562, 280142, 281043, 281182, 275980, 275367, 279110, 286397, 290646,
                           290031, 292671, 288690, 284394, 276904, 273938, 272279, 274073, 278491, 284542, 293014,
                           302283, 315814, 320656, 305455, 301294, 292094, 289329, 291644, 295996, 306629, 311210,
                           310965, 308570, 301006, 294739, 289118, 284299, 281711, 273454, 267315, 266855, 258500,
                           255594, 253075, 244955, 247603, 256765, 216289, 207354, 198505, 179676, 177011, 166141,
                           161033, 155055, 147640, 143252, 136551, 127863, 122990, 119956, 116772, 117834, 115130,
                           109206, 105283, 99228, 94483, 87646, 79648, 72919, 66742, 59213, 51505, 39007, 33163,
                           29276, 24928, 21125, 16691, 12615, 9566, 6976, 5048, 3332, 2314, 1519, 2414]

age_distributions[2011] = [290397, 294616, 292984, 291934, 288183, 288653, 279838, 275180, 272217, 271746, 275686,
                           276441, 277469, 277454, 280815, 282465, 289336, 289174, 292925, 299559, 312219, 323484,
                           323359, 324944, 327657, 331538, 334253, 332610, 333695, 326074, 321760, 310782, 305084,
                           299452, 299083, 300082, 305275, 312458, 320897, 335198, 340507, 322194, 318296, 306359,
                           299888, 299188, 302517, 310908, 314500, 314724, 313813, 303413, 299149, 292023, 285665,
                           281701, 273478, 265048, 262247, 253519, 250362, 245761, 238933, 241011, 249933, 211529,
                           203071, 193609, 174732, 171319, 159354, 153253, 145970, 137637, 131457, 125108, 116400,
                           110183, 105671, 100979, 100566, 95694, 88847, 83149, 75776, 69297, 61922, 53981, 46622,
                           40451, 33372, 25978, 18124, 14479, 11540, 8699, 6622, 4451, 3044, 1973, 3052]

age_distributions[2016] = [318860, 312044, 311507, 316679, 314536, 314636, 316919, 312612, 313041, 310073, 299311,
                           287662, 283993, 280529, 280195, 286211, 289244, 290891, 298160, 310648, 321848, 334388,
                           338048, 346565, 353225, 361251, 367486, 362360, 362812, 360387, 365548, 361853, 360619,
                           358131, 347934, 340084, 326874, 317581, 312311, 310612, 313765, 315206, 324542, 330689,
                           342574, 346500, 325572, 320521, 310318, 302019, 302855, 302117, 313619, 315831, 314054,
                           312054, 301363, 293793, 288287, 280418, 276193, 265300, 258632, 255922, 248844, 246459,
                           240521, 232904, 233837, 239352, 200795, 189893, 180186, 161266, 158056, 145997, 138527,
                           130221, 121687, 114768, 106750, 96613, 89781, 83735, 78224, 74920, 68766, 60385, 54341,
                           46997, 40693, 33531, 27275, 21596, 17010, 12855, 8779, 5346, 4023, 2640, 3522]

age_distributions[2021] = [294942, 300985, 303531, 310762, 320867, 319215, 323201, 326662, 326362, 324615, 328156, 325008,
                      324756, 321039, 308300, 297361, 291812, 288940, 292799, 309073, 320214, 322989, 329473, 341155,
                      351376, 362851, 365386, 368946, 372942, 381937, 383861, 379461, 377137, 376839, 379374, 377818,
                      374369, 373728, 361807, 352493, 335482, 328484, 319912, 318020, 318735, 321978, 327357, 334920,
                      346974, 350107, 327029, 322451, 309349, 302809, 301766, 305186, 313353, 316740, 313758, 310584,
                      299049, 292874, 285392, 277561, 271044, 262294, 254108, 250535, 242494, 238666, 233201, 224723,
                      223535, 226702, 186500, 175211, 162870, 144027, 138663, 125724, 118356, 109648, 100136, 91554,
                      81633, 71888, 63294, 56622, 49861, 45015, 38794, 31619, 25650, 19893, 15823, 11582,
                      8080, 5493, 3682, 5299]

age_distributions[2024] = [290273, 294140, 314380, 306475, 304822, 312523, 315284, 322093, 331378, 329264, 332697, 335957,
                      335843, 333212, 336567, 333839, 334432, 331089, 326702, 335882, 340771, 339951, 348670, 373366,
                      385283, 386277, 393204, 399777, 404058, 410319, 407166, 406433, 404754, 409721, 409105, 402172,
                      397489, 395612, 396305, 392898, 388272, 385597, 372591, 361338, 343466, 334802, 324720, 321930,
                      322107, 324603, 329059, 336024, 347445, 350000, 326709, 321473, 308141, 301135, 299827, 302851,
                      310528, 313294, 309968, 306174, 294002, 287194, 279863, 271535, 264951, 255548, 246581, 242228,
                      233629, 229160, 222612, 213702, 211191, 212113, 173612, 161493, 148185, 129533, 122709, 109596,
                      101343, 91817, 81825, 72631, 62803, 53030, 44521, 38226, 31777, 27030, 21868, 16548,
                      12198, 8849, 6794, 4493, 6363]

age_distributions[2025] = \
    [299868, 292641, 297299, 317661, 309974, 308754, 316300, 318696, 325414, 334684, 332482, 335866, 339173, 338931,
     336115, 339736, 337187, 338118, 342149, 347170, 350252, 351531, 355044, 368697, 389343, 398744, 398981, 405125,
     410034, 412703, 418199, 413319, 410965, 408824, 413817, 413260, 405683, 401190, 399125, 399551, 395948, 390993,
     388101, 374835, 363000, 344728, 335895, 325571, 322410, 322462, 324729, 329198, 335994, 347266, 349710, 326201,
     321085, 307473, 300328, 298963, 301761, 309521, 312180, 308617, 304563, 292367, 285544, 278163, 269323, 262716,
     253173, 243949, 239482, 230400, 225718, 218556, 209301, 206733, 207652, 168985, 156548, 143042, 124239, 117064,
     103789, 95250, 85461, 75529, 66329, 56441, 46766, 38396, 32239, 26151, 21925, 17414, 12784, 9193, 6511, 5039, 7345]

# The next step is to define a variable containing the "living arrangement propensities".
# This variable contains the proportion of each age group residing in each type of household.
# This data is  collected at each census.
# Reference: https://www.abs.gov.au/statistics/people/population/household-and-family-projections-australia/2021-2046/3236ds01_2021-2046_Living_arrangement_propensities.xlsx
living_propensities_datasets = {}

# The next step is to define the below variable containing the "living arrangement propensities".
# This variable contains the proportion of each age group residing in each type of household.
# This data is  collected at each census.
# Note that rows of zeroes in the below variable correspond to blank rows between categories.
# Reference: https://www.abs.gov.au/AUSSTATS/subscriber.nsf/log?openagent&32360do005_20062031.xls&3236.0&Data%20Cubes&F8A889B31D7CA870CA25773B0017EC1D&0&2006%20to%202031&08.06.2010&Latest
living_propensities_datasets[1996] = [
    [0, 0, 0, 0.7, 8.2, 28.5, 53.9, 66.2, 67.1, 59.7, 45.6, 30.8, 19.7, 12.1, 7.3, 4.5, 2.7, 1.4],
    [85.3, 82.8, 80.7, 66.6, 33.4, 11.9, 4.1, 2, 1.1, 0.6, 0.3, 0.1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0.8, 0.7, 0.5, 0.4, 0.2, 0.2, 0.2, 0.3, 0.6, 0.9, 1.3, 1.7, 2.2, 2.7, 2.9],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1.6, 14.5, 25.8, 16.5, 9.5, 10.1, 18.4, 32.5, 46.3, 54.4, 56.7, 53.6, 45.1, 32.3, 15.5],
    [0, 0, 0, 0.5, 0.5, 0.3, 0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 0.3, 0.3, 0.5, 0.9, 1.7, 3.3],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0.1, 0.1, 0.3, 0.5, 0.9, 1.4, 1.6, 1.4, 1.1, 0.9, 0.8, 0.8, 0.8, 0.9, 1],
    [0, 0, 0, 0.7, 3.1, 4.5, 5.6, 6.5, 6.7, 5.7, 4.4, 3.4, 3.1, 3.1, 3.3, 3.7, 4.2, 4.9],
    [14.6, 17.1, 18.5, 15.1, 7.6, 3.7, 2.1, 1.7, 1.5, 1.4, 1.2, 1, 0.7, 0.3, 0.1, 0, 0, 0],
    [0, 0, 0, 0.5, 0.4, 0.3, 0.2, 0.2, 0.2, 0.2, 0.3, 0.4, 0.5, 0.5, 0.6, 0.7, 0.8, 0.9],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2.1, 3.8, 2.2, 1.1, 0.7, 0.5, 0.5, 0.5, 0.7, 0.9, 1.2, 1.5, 1.7, 1.8, 1.6],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 4.5, 15.5, 10.4, 5.1, 2.9, 2.3, 2.1, 2.1, 2, 1.9, 1.8, 1.6, 1.5, 1.2, 0.9],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0.8, 3.4, 5.1, 5.3, 5, 4.8, 4.8, 5.1, 5.6, 6.2, 6.9, 7.2, 7.9, 8.4, 7.3],
    [0, 0, 0, 0.8, 2.9, 3.3, 2.9, 2.6, 2.8, 3.5, 4.8, 6.5, 9.2, 13.2, 18.8, 25.3, 29.9, 25.5],
    [0.1, 0.1, 0.8, 3.3, 2.4, 1.3, 0.9, 0.8, 0.7, 0.7, 0.8, 0.9, 1.1, 1.5, 2.6, 5.6, 13.2, 34.6]]

# We also need to know the average number of people per group household and per "other family" household.
# To calculate this, we take weighted means of the 1996 census Basic Community Profiles, which shows the number of
# group households and "other family" households with 1 to 6+ inhabitants, and total of each household type.
# The below are from Table 26 and assume an insignificant number of households with more than 6 inhabitants.
# https://ia801501.us.archive.org/30/items/1996-01-bcp-0-australia/1996_01_BCP_0_Australia.pdf
# These come out to 2.32 for "other family" and 2.33 for group households.
other_family_household_size = (62388 * 2 + 16270 *3 + 3524 * 4 + 731 * 5 + 241 * 6) / 83158
group_household_size = (200273*2 + 48455*3 + 13090*4 + 3026*5 + 1158*6) / 266002

# We also need to know the average number of people living in group households
# Reference: https://www.abs.gov.au/statistics/people/population/household-and-family-projections-australia/2021-2046
group_household_size = 2.3
other_family_group_household_size = 2.5

# For each year, calculate the number of homes needed
households_formed_if_affordable = []
for age_distribution_year in [1996, 2001, 2006, 2011, 2016, 2021, 2024, 2025]:

    age_distribution = age_distributions[age_distribution_year]
    # The age structure table consists of the number of people of each age, from 0 to 100+.
    # However, the living propensities are grouped in 5 year age brackets, such as 0-4, up to 85+.
    # Therefore, we use the following code block to split the age structure table into these brackets
    population_by_bracket = {}
    for start in range(0, 85, 5):
        end = start + 4
        population_by_bracket[f"{start}-{end}"] = sum(age_distribution[start:end+1])
    population_by_bracket["85+"] = sum(age_distribution[85:])

    # Calculate the number of households that would be formed with 2001 propensities
    total_households = 0
    for i, bracket_population in enumerate(population_by_bracket.values()):
        # Number of partners living in family households with 2 partners. Divide by 2, because 2 partners.
        total_households = total_households + living_propensities_datasets[1996][0][i] / 100 * bracket_population / 2
        # Number of partners living in 2 partner households without children. Divide by 2, because 2 partners.
        total_households = total_households + living_propensities_datasets[1996][4][i] / 100 * bracket_population / 2
        # Number of male parents living in single parent households with children. Divide by 1, because 1 parent.
        total_households = total_households + living_propensities_datasets[1996][7][i] / 100 * bracket_population / 1
        # Number of female parents living in single parent households with children. Divide by 1, because 1 parent.
        total_households = total_households + living_propensities_datasets[1996][8][i] / 100 * bracket_population / 1
        # Number of related people living in an "other family" household. Divide by average other family group household size.
        total_households = total_households + living_propensities_datasets[1996][12][i] / 100 * bracket_population / other_family_group_household_size
        # Number of unrelated people living in an "other family" household. Divide by average other family group household size.
        total_households = total_households + living_propensities_datasets[1996][14][i] / 100 * bracket_population / group_household_size
        # Number of males living by themselves. Divide by 1, because 1 person per household.
        total_households = total_households + living_propensities_datasets[1996][16][i] / 100 * bracket_population / 1
        # Number of females living by themselves. Divide by 1, because 1 person per household.
        total_households = total_households + living_propensities_datasets[1996][17][i] / 100 * bracket_population / 1

    # Record the number of homes that would be formed
    households_formed_if_affordable.append(total_households)

# Plot the results
years = [1996, 2001, 2006, 2011, 2016, 2021, 2024, 2025]
households_percentage_increases = []
for households_formed_if_affordable_datapoint in households_formed_if_affordable:
    households_percentage_increase = ((households_formed_if_affordable_datapoint - households_formed_if_affordable[0])
                                     / households_formed_if_affordable[0]) * 100
    households_percentage_increases.append(households_percentage_increase)

base = june_30th_housing_totals[1996]
homes_percentage_increases = [(june_30th_housing_totals[year] - base) / base * 100 for year in years]

# plt.plot(years, households_formed_if_affordable)
plt.plot(years, households_percentage_increases, marker="o", label="Households formed (if affordable)")
plt.plot(years, homes_percentage_increases, marker="s", label="Total dwellings")
plt.xlabel("Year")
plt.ylabel("Households formed (if affordable)")
plt.title("Households Formed vs Time")
plt.legend()  
plt.show()

# print(f'Population in 1996 = {sum(age_distributions[1996])}')
print(f'Percentage increase in homes built between 1996 and 2025 = {homes_percentage_increases[-1]:.2f}%')
print(f'Percentage increase in homes required between 1996 and 2025 = {households_percentage_increases[-1]:.2f}%')
print(f'So, housing requirement has outpaced home construction by {households_percentage_increases[-1] - homes_percentage_increases[-1]:.2f}%')
print(f'This means the number of people without sufficient housing is: {(households_percentage_increases[-1] - homes_percentage_increases[-1])*27e6/100:.0f}')
