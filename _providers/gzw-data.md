---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GZW Data API Agentic Access
  operation_count: 362
  slug: gzw-data-agentic-access
  summary_line: 362 operations
api_count: 1
apis:
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Ammo API from GZW Data API — 4 operation(s) for ammo.
  name: GZW Data API Ammo API
  phrasing_intents:
  - id: getApiAmmo
    intent: List the ammo API endpoint
    question: What does the /api/ammo endpoint return?
  - id: getApiAmmoById
    intent: Get one ammo record
    question: How do I look up a single ammo record by id?
  - id: getApiV1Ammo
    intent: List all ammo items
    question: What types of ammunition does the game have?
  - id: getApiV1AmmoById
    intent: Get one v1 ammo record
    question: How do I fetch a v1 ammo record by id?
  phrasing_ops: 4
  slug: gzw-data-ammo-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Apparel Items API from GZW Data API — 4 operation(s) for apparel items.
  name: GZW Data API Apparel Items API
  phrasing_intents:
  - id: getApiApparelItems
    intent: List apparel items (legacy path)
    question: What apparel items are available on the legacy /api path?
  - id: getApiApparelItemsById
    intent: Get one apparel item (legacy path)
    question: How do I fetch a single apparel item by id on the legacy path?
  - id: getApiV1ApparelItems
    intent: List apparel items (v1 path)
    question: Which apparel items exist on the v1 path?
  - id: getApiV1ApparelItemsById
    intent: Get one apparel item
    question: What does a piece of apparel wear in the game?
  phrasing_ops: 4
  slug: gzw-data-apparel-items-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Armor API from GZW Data API — 2 operation(s) for armor.
  name: GZW Data API Armor API
  phrasing_intents:
  - id: getApiArmor
    intent: List armor (vests, helmets, glasses)
    question: What vests, helmets and glasses are available in the game?
  - id: getApiV1Armor
    intent: List armor via the v1 endpoint
    question: Which v1 endpoint returns the armor list?
  phrasing_ops: 2
  slug: gzw-data-armor-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Auxiliary API from GZW Data API — 4 operation(s) for auxiliary.
  name: GZW Data API Auxiliary API
  phrasing_intents:
  - id: getApiAuxiliary
    intent: List auxiliary records
    question: What auxiliary data is available in the auxiliary endpoint?
  - id: getApiAuxiliaryById
    intent: Get an auxiliary record
    question: How do I fetch one auxiliary record by id?
  - id: getApiV1Auxiliary
    intent: List auxiliary records (v1)
    question: What auxiliary data does the v1 auxiliary endpoint return?
  - id: getApiV1AuxiliaryById
    intent: Look up a v1 auxiliary record by id
    question: Can I fetch a single v1 auxiliary record when I already know its ID?
  phrasing_ops: 4
  slug: gzw-data-auxiliary-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Backpacks API from GZW Data API — 4 operation(s) for backpacks.
  name: GZW Data API Backpacks API
  phrasing_intents:
  - id: getApiBackpacks
    intent: List backpacks (v1)
    question: What backpacks are available in the v1 backpacks list?
  - id: getApiBackpacksById
    intent: Get a backpacks record (v1)
    question: Can I fetch a backpacks record by ID using the v1 backpacks endpoint?
  - id: getApiV1Backpacks
    intent: List backpacks (v2)
    question: What backpacks does the v2 backpacks list return?
  - id: getApiV1BackpacksById
    intent: Get a backpacks record (v2)
    question: How do I read a backpacks record with the current backpacks API?
  phrasing_ops: 4
  slug: gzw-data-backpacks-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Barrels API from GZW Data API — 4 operation(s) for barrels.
  name: GZW Data API Barrels API
  phrasing_intents:
  - id: getApiBarrels
    intent: List the v0 barrels
    question: What are the 28 barrels in the v0 API?
  - id: getApiBarrelsById
    intent: Get one v0 barrel
    question: How do I fetch a single barrel by id from the v0 API?
  - id: getApiV1Barrels
    intent: List the v1 barrels
    question: What barrels does the v1 API return?
  - id: getApiV1BarrelsById
    intent: Get a barrel record
    question: Can I fetch one barrel by id?
  phrasing_ops: 4
  slug: gzw-data-barrels-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Belts API from GZW Data API — 4 operation(s) for belts.
  name: GZW Data API Belts API
  phrasing_intents:
  - id: getApiBelts
    intent: List the v0 belts
    question: What belts are in the v0 API?
  - id: getApiBeltsById
    intent: Get one v0 belt by id
    question: How do I fetch a single belt from the v0 API?
  - id: getApiV1Belts
    intent: List the v1 belts
    question: What belts are in the v1 API?
  - id: getApiV1BeltsById
    intent: Get one v1 belt by id
    question: How do I fetch a single belt from the v1 API?
  phrasing_ops: 4
  slug: gzw-data-belts-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Binoculars API from GZW Data API — 4 operation(s) for binoculars.
  name: GZW Data API Binoculars API
  phrasing_intents:
  - id: getApiBinoculars
    intent: List binoculars records (v1)
    question: What binoculars records are available in the v1 API?
  - id: getApiBinocularsById
    intent: Get one binoculars record (v1)
    question: How do I fetch a single binoculars record by id in the v1 API?
  - id: getApiV1Binoculars
    intent: List all binoculars records
    question: What binoculars data is available in the Gray Zone Warfare game?
  - id: getApiV1BinocularsById
    intent: Get one binoculars record
    question: How do I look up a single binoculars record by id?
  phrasing_ops: 4
  slug: gzw-data-binoculars-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Boots API from GZW Data API — 4 operation(s) for boots.
  name: GZW Data API Boots API
  phrasing_intents:
  - id: getApiBoots
    intent: List boots records (v1)
    question: What boots records are available in the v1 boots endpoint?
  - id: getApiBootsById
    intent: Get one boots record (v1)
    question: How do I fetch a single boots record by id on v1?
  - id: getApiV1Boots
    intent: List boots records (v2)
    question: What boots records exist in the v2 boots endpoint?
  - id: getApiV1BootsById
    intent: Get one boots record (v2)
    question: How do I fetch a single boots record by id on v2?
  phrasing_ops: 4
  slug: gzw-data-boots-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Buffer Tubes API from GZW Data API — 4 operation(s) for buffer tubes.
  name: GZW Data API Buffer Tubes API
  phrasing_intents:
  - id: getApiBufferTubes
    intent: List buffer tubes (v1)
    question: What buffer tubes are available in the v1 API?
  - id: getApiBufferTubesById
    intent: Get one buffer tube (v1)
    question: How do I fetch a single buffer tube by id in the v1 API?
  - id: getApiV1BufferTubes
    intent: List buffer tubes (v2)
    question: Which buffer tubes exist in the v2 API?
  - id: getApiV1BufferTubesById
    intent: Get one buffer tube
    question: How do I look up a single buffer tube by ID?
  phrasing_ops: 4
  slug: gzw-data-buffer-tubes-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Charging Handle API from GZW Data API — 4 operation(s) for charging handle.
  name: GZW Data API Charging Handle API
  phrasing_intents:
  - id: getApiChargingHandle
    intent: List charging handles (legacy)
    question: What charging handles are available on the older charging_handle endpoint?
  - id: getApiChargingHandleById
    intent: Get a charging handle (legacy)
    question: How do I fetch one charging handle by id on the legacy endpoint?
  - id: getApiV1ChargingHandle
    intent: List charging handles (v1)
    question: Which charging handles exist on the v1 charging_handle endpoint?
  - id: getApiV1ChargingHandleById
    intent: Get a charging handle record
    question: What are the stats on a particular charging handle?
  phrasing_ops: 4
  slug: gzw-data-charging-handle-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Cleanup API from GZW Data API — 4 operation(s) for cleanup.
  name: GZW Data API Cleanup API
  phrasing_intents:
  - id: getApiCleanup
    intent: List data cleanup records
    question: Which data cleanup records exist in the Gray Zone Warfare game?
  - id: getApiCleanupById
    intent: Get one cleanup record
    question: What does a specific cleanup record contain?
  - id: getApiV1Cleanup
    intent: List v1 cleanup records
    question: Can I list the v1 cleanup records?
  - id: getApiV1CleanupById
    intent: Get a v1 cleanup record by id
    question: Can I look up a single record from the v1 cleanup endpoint using its id?
  phrasing_ops: 4
  slug: gzw-data-cleanup-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Collimators API from GZW Data API — 4 operation(s) for collimators.
  name: GZW Data API Collimators API
  phrasing_intents:
  - id: getApiCollimators
    intent: List collimators (v1)
    question: What collimators are available in the v1 API?
  - id: getApiCollimatorsById
    intent: Get one collimator (v1)
    question: How do I fetch a single collimator by id in the v1 API?
  - id: getApiV1Collimators
    intent: List collimators (v2)
    question: Which collimators are in the v2 API?
  - id: getApiV1CollimatorsById
    intent: Get one collimator record
    question: How do I look up a collimator by its ID?
  phrasing_ops: 4
  slug: gzw-data-collimators-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Containers API from GZW Data API — 4 operation(s) for containers.
  name: GZW Data API Containers API
  phrasing_intents:
  - id: getApiContainers
    intent: List the game's containers
    question: What containers are available in the game?
  - id: getApiContainersById
    intent: Get one container by id
    question: How do I look up a single container by id?
  - id: getApiV1Containers
    intent: List containers via v1
    question: Can I list containers using the v1 endpoint?
  - id: getApiV1ContainersById
    intent: Get one container via v1
    question: How do I fetch a container by id with the v1 API?
  phrasing_ops: 4
  slug: gzw-data-containers-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Contract API from GZW Data API — 4 operation(s) for contract.
  name: GZW Data API Contract API
  phrasing_intents:
  - id: getApiContract
    intent: List the API contract
    question: What does the API contract contain?
  - id: getApiContractById
    intent: Get one API contract record
    question: How do I look up a single contract by id?
  - id: getApiV1Contract
    intent: List all contracts
    question: What contracts do I have defined?
  - id: getApiV1ContractById
    intent: Retrieve a Gray Zone Warfare contract by id
    question: Which Gray Zone Warfare contract has this id, and what are its details?
  phrasing_ops: 4
  slug: gzw-data-contract-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Contracts API from GZW Data API — 4 operation(s) for contracts.
  name: GZW Data API Contracts API
  phrasing_intents:
  - id: getApiContracts
    intent: List contracts (v1)
    question: What contracts are available in the v1 API?
  - id: getApiContractsById
    intent: Get one contract (v1)
    question: How do I fetch a single contract by id on v1?
  - id: getApiV1Contracts
    intent: List contracts (v2)
    question: Which contracts exist in the v2 API?
  - id: getApiV1ContractsById
    intent: Get one contract (v2)
    question: How do I fetch a single contract by id on v2?
  phrasing_ops: 4
  slug: gzw-data-contracts-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Drinks API from GZW Data API — 4 operation(s) for drinks.
  name: GZW Data API Drinks API
  phrasing_intents:
  - id: getApiDrinks
    intent: List drinks (legacy path)
    question: What drinks are available on the legacy drinks path?
  - id: getApiDrinksById
    intent: Get one drink (legacy path)
    question: How do I fetch a single drink by id on the legacy path?
  - id: getApiV1Drinks
    intent: List drinks
    question: What drinks are on offer in the game?
  - id: getApiV1DrinksById
    intent: Get one drink
    question: How do I look up a single drink by id?
  phrasing_ops: 4
  slug: gzw-data-drinks-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Electronics API from GZW Data API — 4 operation(s) for electronics.
  name: GZW Data API Electronics API
  phrasing_intents:
  - id: getApiElectronics
    intent: List the electronics data
    question: What electronics data is available in the electronics endpoint?
  - id: getApiElectronicsById
    intent: Get one electronics record
    question: How do I fetch a single electronics record by id?
  - id: getApiV1Electronics
    intent: List electronics via the v1 endpoint
    question: What does the v1 electronics endpoint return?
  - id: getApiV1ElectronicsById
    intent: Get one electronics record via v1
    question: How do I fetch an electronics record using the v1 path?
  phrasing_ops: 4
  slug: gzw-data-electronics-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Face Cover API from GZW Data API — 4 operation(s) for face cover.
  name: GZW Data API Face Cover API
  phrasing_intents:
  - id: getApiFaceCover
    intent: List face cover records (v1)
    question: What face cover records exist in the v1 API?
  - id: getApiFaceCoverById
    intent: Get a face cover record (v1)
    question: How do I look up one face cover entry by id in v1?
  - id: getApiV1FaceCover
    intent: List face cover records
    question: Which cover images are available for face cover in the game?
  - id: getApiV1FaceCoverById
    intent: Get a face cover item by id
    question: Can I fetch the details of one Gray Zone Warfare face cover by its id?
  phrasing_ops: 4
  slug: gzw-data-face-cover-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Food API from GZW Data API — 4 operation(s) for food.
  name: GZW Data API Food API
  phrasing_intents:
  - id: getApiFood
    intent: List food items (v0)
    question: What food items are available in the v0 food list?
  - id: getApiFoodById
    intent: Get one food item (v0)
    question: How do I fetch a single food item by id on the v0 endpoint?
  - id: getApiV1Food
    intent: List food items (v1)
    question: What food items does the v1 food list return?
  - id: getApiV1FoodById
    intent: Look up a food item by id
    question: What does a specific food item contain, by id?
  phrasing_ops: 4
  slug: gzw-data-food-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Foregrips API from GZW Data API — 4 operation(s) for foregrips.
  name: GZW Data API Foregrips API
  phrasing_intents:
  - id: getApiForegrips
    intent: List foregrips (legacy v1)
    question: What foregrips are available in the legacy v1 API?
  - id: getApiForegripsById
    intent: Get one foregrips record (legacy v1)
    question: How do I fetch a single foregrips item by id on the legacy v1 API?
  - id: getApiV1Foregrips
    intent: List foregrips
    question: Which foregrips are in the current API?
  - id: getApiV1ForegripsById
    intent: Get one foregrip record by id
    question: Can I look up a single foregrip record by its id?
  phrasing_ops: 4
  slug: gzw-data-foregrips-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Front Iron Sights API from GZW Data API — 4 operation(s) for front iron sights.
  name: GZW Data API Front Iron Sights API
  phrasing_intents:
  - id: getApiFrontIronSights
    intent: List front iron sights (v1)
    question: What front iron sights are available in the v1 API?
  - id: getApiFrontIronSightsById
    intent: Get a front iron sight (v1)
    question: How do I look up one front iron sight by id on v1?
  - id: getApiV1FrontIronSights
    intent: List front iron sights (v2)
    question: Which front iron sights does the v2 API return?
  - id: getApiV1FrontIronSightsById
    intent: Get a front iron sight (v2)
    question: How do I fetch one front iron sight by id on v2?
  phrasing_ops: 4
  slug: gzw-data-front-iron-sights-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Funds API from GZW Data API — 4 operation(s) for funds.
  name: GZW Data API Funds API
  phrasing_intents:
  - id: getApiFunds
    intent: List funds records (v1)
    question: What funds records exist in the v1 funds list?
  - id: getApiFundsById
    intent: Get one funds record (v1)
    question: How do I read a single funds record by id on v1?
  - id: getApiV1Funds
    intent: List funds records
    question: What funds records do we have stored?
  - id: getApiV1FundsById
    intent: Retrieve a single v1 funds record
    question: How do I look up one funds entry by its id using the v1 API?
  phrasing_ops: 4
  slug: gzw-data-funds-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Gas Blocks API from GZW Data API — 4 operation(s) for gas blocks.
  name: GZW Data API Gas Blocks API
  phrasing_intents:
  - id: getApiGasBlocks
    intent: List gas blocks (v1)
    question: What gas blocks are available in the v1 API?
  - id: getApiGasBlocksById
    intent: Get one gas block (v1)
    question: How do I fetch a single gas block by id in the v1 API?
  - id: getApiV1GasBlocks
    intent: List gas blocks (v2)
    question: What gas blocks does the v2 API return?
  - id: getApiV1GasBlocksById
    intent: Get a single gas block record
    question: Can I fetch one gas block by its ID?
  phrasing_ops: 4
  slug: gzw-data-gas-blocks-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Gear API from GZW Data API — 4 operation(s) for gear.
  name: GZW Data API Gear API
  phrasing_intents:
  - id: getApiGear
    intent: List gear (v2)
    question: What gear is available in the v2 gear endpoint?
  - id: getApiGearById
    intent: Get one gear item (v2)
    question: How do I look up a single piece of gear by id on v2?
  - id: getApiV1Gear
    intent: List gear (v1)
    question: What gear items does the v1 gear endpoint return?
  - id: getApiV1GearById
    intent: Get one gear item (v1)
    question: How do I fetch a single gear item by id on v1?
  phrasing_ops: 4
  slug: gzw-data-gear-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Glasses API from GZW Data API — 4 operation(s) for glasses.
  name: GZW Data API Glasses API
  phrasing_intents:
  - id: getApiGlasses
    intent: List glasses records (v1)
    question: What glasses records are in the v1 API?
  - id: getApiGlassesById
    intent: Get one glasses record (v1)
    question: How do I fetch a single glasses record by id in v1?
  - id: getApiV1Glasses
    intent: List wearables data
    question: What wearables data is in the API?
  - id: getApiV1GlassesById
    intent: Get one glasses record (v2)
    question: How do I fetch a single glasses record by id in v2?
  phrasing_ops: 4
  slug: gzw-data-glasses-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Gloves API from GZW Data API — 4 operation(s) for gloves.
  name: GZW Data API Gloves API
  phrasing_intents:
  - id: getApiGloves
    intent: List gloves (legacy endpoint)
    question: What gloves are available through the legacy gloves endpoint?
  - id: getApiGlovesById
    intent: Get one gloves record (legacy)
    question: How do I fetch a single glove record with the legacy endpoint?
  - id: getApiV1Gloves
    intent: List gloves (v1 endpoint)
    question: Which gloves are available through the v1 gloves endpoint?
  - id: getApiV1GlovesById
    intent: Get one gloves record (v1)
    question: How do I fetch a single glove record with the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-gloves-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The GZW Data API API from GZW Data API — 2 operation(s) for gzw data api.
  name: GZW Data API GZW Data API
  phrasing_intents:
  - id: getApi
    intent: Get the API root
    question: What does the root of the API return?
  - id: getApiV1
    intent: Get the GZW Data API v1 entry point
    question: What does the v1 entry point of the Gray Zone Warfare data API give back?
  phrasing_ops: 2
  slug: gzw-data-gzw-data-api-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Handguards API from GZW Data API — 4 operation(s) for handguards.
  name: GZW Data API Handguards API
  phrasing_intents:
  - id: getApiHandguards
    intent: List handguards (v1)
    question: What handguards are available in the v1 API?
  - id: getApiHandguardsById
    intent: Get one handguards record (v1)
    question: How do I fetch a single handguards record by id?
  - id: getApiV1Handguards
    intent: List handguards (v2)
    question: Which handguards does the v2 API return?
  - id: getApiV1HandguardsById
    intent: Get one handguards record (v2)
    question: How do I fetch a single handguards record by id with v2?
  phrasing_ops: 4
  slug: gzw-data-handguards-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Headsets API from GZW Data API — 4 operation(s) for headsets.
  name: GZW Data API Headsets API
  phrasing_intents:
  - id: getApiHeadsets
    intent: List headsets (v1)
    question: Which headset models are available in the v1 API?
  - id: getApiHeadsetsById
    intent: Get one headset (v1)
    question: How do I look up a single headset by id in the v1 API?
  - id: getApiV1Headsets
    intent: List headsets (v2)
    question: What headsets does the v2 API return?
  - id: getApiV1HeadsetsById
    intent: Get one headset (v2)
    question: How do I fetch a single headset by id in the v2 API?
  phrasing_ops: 4
  slug: gzw-data-headsets-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Health API from GZW Data API — 2 operation(s) for health.
  name: GZW Data API Health API
  phrasing_intents:
  - id: getApiHealth
    intent: Check the API liveness
    question: Is the API up and responding?
  - id: getApiV1Health
    intent: Check the v1 API liveness
    question: Is the v1 API still up?
  phrasing_ops: 2
  slug: gzw-data-health-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Helmet Mods API from GZW Data API — 2 operation(s) for helmet mods.
  name: GZW Data API Helmet Mods API
  phrasing_intents:
  - id: getApiHelmetMods
    intent: List helmet mods (night vision and mounts)
    question: What night vision and mount mods are available for helmets?
  - id: getApiV1HelmetMods
    intent: List helmet mods (v1 endpoint)
    question: Is there an older v1 endpoint for helmet mods?
  phrasing_ops: 2
  slug: gzw-data-helmet-mods-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Helmet Mounts API from GZW Data API — 4 operation(s) for helmet mounts.
  name: GZW Data API Helmet Mounts API
  phrasing_intents:
  - id: getApiHelmetMounts
    intent: List helmet mounts (legacy path)
    question: What helmet mounts are available on the legacy /api path?
  - id: getApiHelmetMountsById
    intent: Get a legacy helmet mount by id
    question: How do I fetch one helmet mount record from the legacy /api path?
  - id: getApiV1HelmetMounts
    intent: List helmet mounts (v1 path)
    question: Which helmet mounts exist on the v1 path?
  - id: getApiV1HelmetMountsById
    intent: Get a v1 helmet mount by id
    question: How do I fetch one helmet mount record from the v1 path?
  phrasing_ops: 4
  slug: gzw-data-helmet-mounts-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Helmets API from GZW Data API — 4 operation(s) for helmets.
  name: GZW Data API Helmets API
  phrasing_intents:
  - id: getApiHelmets
    intent: List helmets (legacy v1)
    question: What helmets are available in the legacy v1 API?
  - id: getApiHelmetsById
    intent: Get one helmet (legacy v1)
    question: How do I look up a single helmet by id in the legacy v1 API?
  - id: getApiV1Helmets
    intent: List helmets
    question: What types of helmets are in the game?
  - id: getApiV1HelmetsById
    intent: Get one helmet
    question: How do I look up one helmet by id?
  phrasing_ops: 4
  slug: gzw-data-helmets-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Hidden Task API from GZW Data API — 4 operation(s) for hidden task.
  name: GZW Data API Hidden Task API
  phrasing_intents:
  - id: getApiHiddenTask
    intent: List hidden tasks (v0)
    question: What hidden tasks are available on the v0 API?
  - id: getApiHiddenTaskById
    intent: Get a hidden task (v1)
    question: Is there a v1 path for hidden tasks?
  - id: getApiV1HiddenTask
    intent: List hidden tasks (v1)
    question: What hidden tasks exist on the v1 API?
  - id: getApiV1HiddenTaskById
    intent: Get a hidden task (v2)
    question: Which v2 operation fetches hidden tasks by id?
  phrasing_ops: 4
  slug: gzw-data-hidden-task-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Household Item API from GZW Data API — 4 operation(s) for household item.
  name: GZW Data API Household Item API
  phrasing_intents:
  - id: getApiHouseholdItem
    intent: List household items (legacy endpoint)
    question: What household items are available on the legacy household_item endpoint?
  - id: getApiHouseholdItemById
    intent: Get a household item (legacy endpoint)
    question: How do I look up one household item by id on the legacy endpoint?
  - id: getApiV1HouseholdItem
    intent: List household items (v1)
    question: Which household items exist in the v1 API?
  - id: getApiV1HouseholdItemById
    intent: Get a household item (v1)
    question: How do I fetch one household item by id in v1?
  phrasing_ops: 4
  slug: gzw-data-household-item-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Intels API from GZW Data API — 4 operation(s) for intels.
  name: GZW Data API Intels API
  phrasing_intents:
  - id: getApiIntels
    intent: List the intels endpoint
    question: What does the intels endpoint return?
  - id: getApiIntelsById
    intent: Get one intels record
    question: How do I fetch a single intels record?
  - id: getApiV1Intels
    intent: List intels records
    question: Which espionage and intelligence entries does the game's intel database hold?
  - id: getApiV1IntelsById
    intent: Get a single intel entry by id
    question: What are the details of one particular intel entry in the Gray Zone Warfare data?
  phrasing_ops: 4
  slug: gzw-data-intels-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 6
  description: The Items API from GZW Data API — 4 operation(s) for items.
  name: GZW Data API Items API
  phrasing_intents:
  - id: getApiItemsByIdContext
    intent: Get an item with vendor and dataset context
    question: How do I see which vendor and dataset an item comes from?
  - id: getApiItems
    intent: List items (v2)
    question: What items are in the v2 items list?
  - id: getApiItemsById
    intent: Get one item by ID (v2)
    question: How do I fetch a single item by its ID with the v2 endpoint?
  - id: getApiV1ItemsByIdContext
    intent: Get an item with vendor and dataset links
    question: Can I see the vendor details related to an item?
  - id: getApiV1Items
    intent: List items (v1)
    question: What items are in the v1 items list?
  - id: getApiV1ItemsById
    intent: Get an items record by id
    question: How do I fetch one item by its id?
  phrasing_ops: 6
  slug: gzw-data-items-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Jewellery API from GZW Data API — 4 operation(s) for jewellery.
  name: GZW Data API Jewellery API
  phrasing_intents:
  - id: getApiJewellery
    intent: List jewellery items (v0)
    question: What jewellery items are in the v0 jewellery list?
  - id: getApiJewelleryById
    intent: Get one jewellery item (v0)
    question: How do I fetch a single jewellery item by id on the v0 endpoint?
  - id: getApiV1Jewellery
    intent: List jewellery items (v1)
    question: What jewellery items does the v1 jewellery list return?
  - id: getApiV1JewelleryById
    intent: Get a jewellery piece
    question: How do I look up a single jewellery record by ID?
  phrasing_ops: 4
  slug: gzw-data-jewellery-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Keycards API from GZW Data API — 4 operation(s) for keycards.
  name: GZW Data API Keycards API
  phrasing_intents:
  - id: getApiKeycards
    intent: List keycard records
    question: What keycard records are available?
  - id: getApiKeycardsById
    intent: Get a keycard record
    question: How do I look up one keycard by id?
  - id: getApiV1Keycards
    intent: List keycard records (v1)
    question: Which keycard records exist in the v1 API?
  - id: getApiV1KeycardsById
    intent: Get a keycard record (v1)
    question: How do I fetch one keycard by id on the v1 API?
  phrasing_ops: 4
  slug: gzw-data-keycards-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Keys API from GZW Data API — 4 operation(s) for keys.
  name: GZW Data API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List the game data API keys
    question: Which API keys are registered for the game data access?
  - id: getApiKeysById
    intent: Get one game data API key
    question: How do I look up a single data key by id?
  - id: getApiV1Keys
    intent: List the v1 game data API keys
    question: Can I list the v1 game data keys?
  - id: getApiV1KeysById
    intent: Get one v1 game data API key
    question: How do I fetch a single v1 data key by id?
  phrasing_ops: 4
  slug: gzw-data-keys-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Laboratory Supplies API from GZW Data API — 4 operation(s) for laboratory supplies.
  name: GZW Data API Laboratory Supplies API
  phrasing_intents:
  - id: getApiLaboratorySupplies
    intent: List laboratory supplies (legacy)
    question: What laboratory supplies are available in the legacy API?
  - id: getApiLaboratorySuppliesById
    intent: Get one laboratory supply (legacy)
    question: How do I look up a single lab supply by id on the legacy API?
  - id: getApiV1LaboratorySupplies
    intent: List laboratory supplies (v1)
    question: What lab supplies does the v1 API return?
  - id: getApiV1LaboratorySuppliesById
    intent: Get one laboratory supply (v1)
    question: How do I fetch a single lab supply by id on the v1 API?
  phrasing_ops: 4
  slug: gzw-data-laboratory-supplies-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Lockboxes API from GZW Data API — 4 operation(s) for lockboxes.
  name: GZW Data API Lockboxes API
  phrasing_intents:
  - id: getApiLockboxes
    intent: List lockboxes (v1.0)
    question: Which lockboxes are in the game?
  - id: getApiLockboxesById
    intent: Get a lockbox (v1.0)
    question: What are the details of one lockbox?
  - id: getApiV1Lockboxes
    intent: List lockboxes (v2.0)
    question: Which lockboxes exist in the v2.0 API?
  - id: getApiV1LockboxesById
    intent: Get a lockbox (v2.0)
    question: What are the details of one v2.0 lockbox?
  phrasing_ops: 4
  slug: gzw-data-lockboxes-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Loot Container API from GZW Data API — 4 operation(s) for loot container.
  name: GZW Data API Loot Container API
  phrasing_intents:
  - id: getApiLootContainer
    intent: List loot containers (v1)
    question: Which loot containers are available in the v1 API?
  - id: getApiLootContainerById
    intent: Get one loot container (v1)
    question: How do I look up a single loot container by id in v1?
  - id: getApiV1LootContainer
    intent: List loot containers (v2)
    question: Which loot containers exist in the v2 API?
  - id: getApiV1LootContainerById
    intent: Get one loot container (v2)
    question: How do I fetch a single loot container by id in v2?
  phrasing_ops: 4
  slug: gzw-data-loot-container-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Loot Containers API from GZW Data API — 4 operation(s) for loot containers.
  name: GZW Data API Loot Containers API
  phrasing_intents:
  - id: getApiLootContainers
    intent: List loot containers (legacy path)
    question: Which loot containers are available on the legacy loot_containers path?
  - id: getApiLootContainersById
    intent: Get one loot container (legacy path)
    question: How do I fetch a single loot container by id on the legacy path?
  - id: getApiV1LootContainers
    intent: List loot containers (v1 path)
    question: Which loot containers exist on the v1 loot_containers path?
  - id: getApiV1LootContainersById
    intent: Look up a loot container
    question: How do I see a single loot container by ID?
  phrasing_ops: 4
  slug: gzw-data-loot-containers-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Loot Items API from GZW Data API — 4 operation(s) for loot items.
  name: GZW Data API Loot Items API
  phrasing_intents:
  - id: getApiLootItems
    intent: List loot items (v1)
    question: What loot items are available in the v1 API?
  - id: getApiLootItemsById
    intent: Get one loot item (v1)
    question: How do I look up a single loot item by id in the v1 API?
  - id: getApiV1LootItems
    intent: List loot items (v1)
    question: Which loot items does the v1 API return?
  - id: getApiV1LootItemsById
    intent: Get one loot item record
    question: What does one loot item record from the game contain?
  phrasing_ops: 4
  slug: gzw-data-loot-items-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Magazines API from GZW Data API — 4 operation(s) for magazines.
  name: GZW Data API Magazines API
  phrasing_intents:
  - id: getApiMagazines
    intent: List the old magazines endpoint
    question: What does the legacy /api/magazines endpoint return?
  - id: getApiMagazinesById
    intent: Get one magazine record (legacy)
    question: How do I fetch a single magazine by id on the legacy endpoint?
  - id: getApiV1Magazines
    intent: List magazines via the v1 API
    question: What does the v1 /api/v1/magazines endpoint return?
  - id: getApiV1MagazinesById
    intent: Look up a magazines record
    question: What details are stored in one magazines record?
  phrasing_ops: 4
  slug: gzw-data-magazines-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Main Task API from GZW Data API — 4 operation(s) for main task.
  name: GZW Data API Main Task API
  phrasing_intents:
  - id: getApiMainTask
    intent: List main task records
    question: What main tasks are tracked in the game?
  - id: getApiMainTaskById
    intent: Get one main task record
    question: How do I look up a single main task by id?
  - id: getApiV1MainTask
    intent: List main task records (v1)
    question: Can I fetch main task records through the v1 endpoint?
  - id: getApiV1MainTaskById
    intent: Get one main task record (v1)
    question: How do I fetch a single main task through the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-main-task-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Medical API from GZW Data API — 4 operation(s) for medical.
  name: GZW Data API Medical API
  phrasing_intents:
  - id: getApiMedical
    intent: List medical records
    question: What medical records are available in the medical endpoint?
  - id: getApiMedicalById
    intent: Get one medical record
    question: How do I fetch a single medical record by id?
  - id: getApiV1Medical
    intent: List medical records via v1
    question: Can I list medical records through the v1 endpoint?
  - id: getApiV1MedicalById
    intent: Get one medical record via v1
    question: How do I fetch a medical record through the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-medical-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Metadata API from GZW Data API — 4 operation(s) for metadata.
  name: GZW Data API Metadata API
  phrasing_intents:
  - id: getApiMetadata
    intent: Get the full dataset schema metadata
    question: What does the full dataset schema look like?
  - id: getApiMetadataByDataset
    intent: Get the schema metadata for one dataset
    question: What columns and types does one dataset have?
  - id: getApiV1Metadata
    intent: Get v1 dataset schema metadata
    question: What does the v1 dataset schema metadata contain?
  - id: getApiV1MetadataByDataset
    intent: Get the schema for a dataset
    question: What columns does a dataset's schema define?
  phrasing_ops: 4
  slug: gzw-data-metadata-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Military Equipment API from GZW Data API — 4 operation(s) for military equipment.
  name: GZW Data API Military Equipment API
  phrasing_intents:
  - id: getApiMilitaryEquipment
    intent: List military equipment (v0)
    question: What military equipment is available in the v0 endpoint?
  - id: getApiMilitaryEquipmentById
    intent: Get one military equipment item (v0)
    question: How do I look up a single military equipment item by id on v0?
  - id: getApiV1MilitaryEquipment
    intent: List military equipment (v1)
    question: What military equipment is in the v1 endpoint?
  - id: getApiV1MilitaryEquipmentById
    intent: Get one piece of military equipment
    question: What are the details of a specific military equipment item?
  phrasing_ops: 4
  slug: gzw-data-military-equipment-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Military Material API from GZW Data API — 4 operation(s) for military material.
  name: GZW Data API Military Material API
  phrasing_intents:
  - id: getApiMilitaryMaterial
    intent: List military material records (v0)
    question: What military equipment records are in the v0 API?
  - id: getApiMilitaryMaterialById
    intent: Get one military material record (v0)
    question: How do I fetch a single military equipment record by id on the v0 API?
  - id: getApiV1MilitaryMaterial
    intent: List military material records (v1)
    question: Which military equipment records exist in the v1 API?
  - id: getApiV1MilitaryMaterialById
    intent: Look up a record of military material
    question: How do I view one item of military material by its ID?
  phrasing_ops: 4
  slug: gzw-data-military-material-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Mortar Rounds API from GZW Data API — 4 operation(s) for mortar rounds.
  name: GZW Data API Mortar Rounds API
  phrasing_intents:
  - id: getApiMortarRounds
    intent: List mortar rounds (legacy path)
    question: What mortar rounds are available on the older /api path?
  - id: getApiMortarRoundsById
    intent: Get one mortar round (legacy path)
    question: How do I fetch a single mortar round by id on the older path?
  - id: getApiV1MortarRounds
    intent: List mortar rounds (v1 path)
    question: Which mortar rounds exist on the v1 path?
  - id: getApiV1MortarRoundsById
    intent: Get one mortar round record
    question: How do I fetch one mortar round by its ID?
  phrasing_ops: 4
  slug: gzw-data-mortar-rounds-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Mounts API from GZW Data API — 4 operation(s) for mounts.
  name: GZW Data API Mounts API
  phrasing_intents:
  - id: getApiMounts
    intent: List mounts (legacy v0)
    question: What mounts are available in the legacy v0 mounts endpoint?
  - id: getApiMountsById
    intent: Get one mount (legacy v0)
    question: How do I look up a single mount by id on the legacy v0 endpoint?
  - id: getApiV1Mounts
    intent: List mounts (v1)
    question: Which mounts are in the v1 mounts list?
  - id: getApiV1MountsById
    intent: Get one mount (v1)
    question: How do I fetch a single mount by id on the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-mounts-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Muzzle Devices API from GZW Data API — 4 operation(s) for muzzle devices.
  name: GZW Data API Muzzle Devices API
  phrasing_intents:
  - id: getApiMuzzleDevices
    intent: List muzzle devices (legacy path)
    question: What muzzle devices are available on the legacy /api path?
  - id: getApiMuzzleDevicesById
    intent: Get one muzzle device (legacy path)
    question: How do I look up a muzzle device by id on the legacy path?
  - id: getApiV1MuzzleDevices
    intent: List muzzle devices
    question: Which muzzle devices are in the game?
  - id: getApiV1MuzzleDevicesById
    intent: Get one muzzle device
    question: How do I fetch a muzzle device by id on the v1 path?
  phrasing_ops: 4
  slug: gzw-data-muzzle-devices-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Night Vision API from GZW Data API — 4 operation(s) for night vision.
  name: GZW Data API Night Vision API
  phrasing_intents:
  - id: getApiNightVision
    intent: List night vision records
    question: What night vision records are available in the night_vision endpoint?
  - id: getApiNightVisionById
    intent: Get a night vision record
    question: How do I fetch one night vision record by id?
  - id: getApiV1NightVision
    intent: List night vision records (v1)
    question: What night vision records does the v1 night_vision endpoint return?
  - id: getApiV1NightVisionById
    intent: Get a night vision record (v1)
    question: How do I fetch one night vision record by id through the v1 path?
  phrasing_ops: 4
  slug: gzw-data-night-vision-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Paper API from GZW Data API — 4 operation(s) for paper.
  name: GZW Data API Paper API
  phrasing_intents:
  - id: getApiPaper
    intent: Get the paper endpoint
    question: What does the /api/paper endpoint return?
  - id: getApiPaperById
    intent: Get a paper record by id
    question: How do I fetch one paper record by id?
  - id: getApiV1Paper
    intent: List paper records
    question: What paper records are in the database?
  - id: getApiV1PaperById
    intent: Get one paper record
    question: How do I look up a single paper by id?
  phrasing_ops: 4
  slug: gzw-data-paper-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Pistol Grips API from GZW Data API — 4 operation(s) for pistol grips.
  name: GZW Data API Pistol Grips API
  phrasing_intents:
  - id: getApiPistolGrips
    intent: List pistol grips (v1)
    question: What grip options are available for pistols in the game?
  - id: getApiPistolGripsById
    intent: Get one pistol grip (v1)
    question: What are the stats of a specific v1 pistol grip?
  - id: getApiV1PistolGrips
    intent: List pistol grips (v2)
    question: Which pistol grips are in the current v2 endpoint?
  - id: getApiV1PistolGripsById
    intent: Get one pistol grip (v2)
    question: What stats does a particular v2 pistol grip have?
  phrasing_ops: 4
  slug: gzw-data-pistol-grips-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  description: The Plate Carrier API from GZW Data API — 4 operation(s) for plate carrier.
  name: GZW Data API Plate Carrier API
  phrasing_intents:
  - id: getApiPlateCarrier
    intent: List plate carrier records (v1)
    question: What plate carrier records exist in the v1 API?
  - id: getApiPlateCarrierById
    intent: Get a plate carrier record (v1)
    question: How do I fetch one plate carrier record by id on v1?
  - id: getApiV1PlateCarrier
    intent: List plate carriers
    question: Which plate carriers are in the game?
  - id: getApiV1PlateCarrierById
    intent: Get one plate carrier
    question: How do I look up a single plate carrier by id?
  phrasing_ops: 4
  slug: gzw-data-plate-carrier-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Plate Carriers API from GZW Data API — 4 operation(s) for plate carriers.
  name: GZW Data API Plate Carriers API
  phrasing_intents:
  - id: getApiPlateCarriers
    intent: List plate carriers (legacy v0)
    question: What plate carriers are available in the legacy v0 API?
  - id: getApiPlateCarriersById
    intent: Get one plate carrier (legacy v0)
    question: How do I look up a single plate carrier by id on the legacy v0 API?
  - id: getApiV1PlateCarriers
    intent: List plate carriers (v1)
    question: Which plate carriers exist in the v1 API?
  - id: getApiV1PlateCarriersById
    intent: Get one plate carrier
    question: What are the stats of a plate carrier by its id?
  phrasing_ops: 4
  slug: gzw-data-plate-carriers-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Provisions API from GZW Data API — 4 operation(s) for provisions.
  name: GZW Data API Provisions API
  phrasing_intents:
  - id: getApiProvisions
    intent: List provisions (v1)
    question: What provisions are available in the v1 API?
  - id: getApiProvisionsById
    intent: Get one provision (v1)
    question: How do I look up a single provision by id in the v1 API?
  - id: getApiV1Provisions
    intent: List provisions (v2)
    question: Which provisions does the v2 API return?
  - id: getApiV1ProvisionsById
    intent: Get one provision (v2)
    question: How do I fetch a single provision by id in the v2 API?
  phrasing_ops: 4
  slug: gzw-data-provisions-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Reading Intel API from GZW Data API — 4 operation(s) for reading intel.
  name: GZW Data API Reading Intel API
  phrasing_intents:
  - id: getApiReadingIntel
    intent: List reading intel records
    question: What reading intel is available in the reading_intel endpoint?
  - id: getApiReadingIntelById
    intent: Get one reading intel record
    question: How do I fetch a single reading intel record by id?
  - id: getApiV1ReadingIntel
    intent: List reading intel via v1
    question: Is there a v1 endpoint for reading intel?
  - id: getApiV1ReadingIntelById
    intent: Get one reading intel via v1
    question: How do I fetch a single reading intel record with the v1 path?
  phrasing_ops: 4
  slug: gzw-data-reading-intel-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Ready API from GZW Data API — 2 operation(s) for ready.
  name: GZW Data API Ready API
  phrasing_intents:
  - id: getApiReady
    intent: Check the API is ready
    question: Is the gzw-data API up and ready?
  - id: getApiV1Ready
    intent: Check the v1 API is ready
    question: Is the v1 API ready?
  phrasing_ops: 2
  slug: gzw-data-ready-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Rear Iron Sights API from GZW Data API — 4 operation(s) for rear iron sights.
  name: GZW Data API Rear Iron Sights API
  phrasing_intents:
  - id: getApiRearIronSights
    intent: List rear iron sights (v1)
    question: What rear iron sights are available in the v1 API?
  - id: getApiRearIronSightsById
    intent: Get one rear iron sight (v1)
    question: How do I look up a single rear sight by id in v1?
  - id: getApiV1RearIronSights
    intent: List rear iron sights (v2)
    question: Which rear sights does the v2 API return?
  - id: getApiV1RearIronSightsById
    intent: Get one rear iron sight (v2)
    question: How do I fetch a single rear sight by id in v2?
  phrasing_ops: 4
  slug: gzw-data-rear-iron-sights-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Removed Content API from GZW Data API — 4 operation(s) for removed content.
  name: GZW Data API Removed Content API
  phrasing_intents:
  - id: getApiRemovedContent
    intent: List removed content (v1)
    question: Which content has been removed from the game?
  - id: getApiRemovedContentById
    intent: Get one removed content record (v1)
    question: What is in a specific removed content record?
  - id: getApiV1RemovedContent
    intent: List removed content
    question: What content has been removed from the game?
  - id: getApiV1RemovedContentById
    intent: Get one removed content record
    question: How do I look up a single removed content entry by id?
  phrasing_ops: 4
  slug: gzw-data-removed-content-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Repair Kits API from GZW Data API — 4 operation(s) for repair kits.
  name: GZW Data API Repair Kits API
  phrasing_intents:
  - id: getApiRepairKits
    intent: List repair kits (v1)
    question: What repair kits are available in the v1 API?
  - id: getApiRepairKitsById
    intent: Get one repair kit (v1)
    question: How do I look up a single repair kit by id in v1?
  - id: getApiV1RepairKits
    intent: List repair kits (v2)
    question: Which repair kits exist in the v2 API?
  - id: getApiV1RepairKitsById
    intent: Get one repair kit (v2)
    question: How do I fetch a single repair kit by id in v2?
  phrasing_ops: 4
  slug: gzw-data-repair-kits-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Rigs API from GZW Data API — 4 operation(s) for rigs.
  name: GZW Data API Rigs API
  phrasing_intents:
  - id: getApiRigs
    intent: List the older API v0 rigs
    question: What rigs are in the older API v0 endpoint?
  - id: getApiRigsById
    intent: Get one older API v0 rig
    question: How do I fetch a single rig from the older API v0?
  - id: getApiV1Rigs
    intent: List the newer API v1 rigs
    question: What rigs are in the newer API v1 endpoint?
  - id: getApiV1RigsById
    intent: Get one newer API v1 rig
    question: How do I fetch a single rig from the newer API v1?
  phrasing_ops: 4
  slug: gzw-data-rigs-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Scopes API from GZW Data API — 4 operation(s) for scopes.
  name: GZW Data API Scopes API
  phrasing_intents:
  - id: getApiScopes
    intent: List the v1 API scopes
    question: What scopes does the v1 API support?
  - id: getApiScopesById
    intent: Get one v1 API scope
    question: How do I look up a single v1 API scope by ID?
  - id: getApiV1Scopes
    intent: List the v2 API scopes
    question: What scopes does the v2 API support?
  - id: getApiV1ScopesById
    intent: Get one v2 API scope
    question: How do I look up a single v2 API scope by ID?
  phrasing_ops: 4
  slug: gzw-data-scopes-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Shirts API from GZW Data API — 4 operation(s) for shirts.
  name: GZW Data API Shirts API
  phrasing_intents:
  - id: getApiShirts
    intent: List shirts (v2)
    question: What shirts are in the v2 shirts endpoint?
  - id: getApiShirtsById
    intent: Get a shirt (v2)
    question: How do I look up one shirt by id on v2?
  - id: getApiV1Shirts
    intent: List shirts (v1)
    question: What shirts does the v1 shirts endpoint return?
  - id: getApiV1ShirtsById
    intent: Get a shirt (v1)
    question: How do I fetch one shirt by id on v1?
  phrasing_ops: 4
  slug: gzw-data-shirts-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Side Task API from GZW Data API — 4 operation(s) for side task.
  name: GZW Data API Side Task API
  phrasing_intents:
  - id: getApiSideTask
    intent: List side tasks (legacy path)
    question: What side tasks are available on the legacy /api path?
  - id: getApiSideTaskById
    intent: Get one side task (legacy path)
    question: How do I fetch a single side task by id on the legacy path?
  - id: getApiV1SideTask
    intent: List side tasks (v1 path)
    question: What side tasks exist on the v1 path?
  - id: getApiV1SideTaskById
    intent: Look up one side task by id
    question: How do I get the details of a single side task by its id?
  phrasing_ops: 4
  slug: gzw-data-side-task-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Slides API from GZW Data API — 4 operation(s) for slides.
  name: GZW Data API Slides API
  phrasing_intents:
  - id: getApiSlides
    intent: List the slides
    question: What are the slides in the API?
  - id: getApiSlidesById
    intent: Get one slide
    question: How do I fetch a single slide by id?
  - id: getApiV1Slides
    intent: List the v1 slides
    question: What does the v1 endpoint return for slides?
  - id: getApiV1SlidesById
    intent: Fetch a slide by id via the v1 endpoint
    question: Can I retrieve one specific slide by id from the v1 slides endpoint?
  phrasing_ops: 4
  slug: gzw-data-slides-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Squad Strike Missions API from GZW Data API — 4 operation(s) for squad strike missions.
  name: GZW Data API Squad Strike Missions API
  phrasing_intents:
  - id: getApiSquadStrikeMissions
    intent: List squad strike missions (v1)
    question: What squad strike missions are available in the v1 API?
  - id: getApiSquadStrikeMissionsById
    intent: Get one squad strike mission (v1)
    question: How do I look up a single squad strike mission by id in the v1 API?
  - id: getApiV1SquadStrikeMissions
    intent: List squad strike missions (v2)
    question: Which squad strike missions exist in the v2 API?
  - id: getApiV1SquadStrikeMissionsById
    intent: Get one squad strike mission (v2)
    question: How do I fetch a single squad strike mission by id in the v2 API?
  phrasing_ops: 4
  slug: gzw-data-squad-strike-missions-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Squad Strike Missions Item API from GZW Data API — 4 operation(s) for squad strike missions item.
  name: GZW Data API Squad Strike Missions Item API
  phrasing_intents:
  - id: getApiSquadStrikeMissionsItem
    intent: List squad strike missions items (v1)
    question: What squad strike missions items are available in the v1 endpoint?
  - id: getApiSquadStrikeMissionsItemById
    intent: Get one squad strike missions item (v1)
    question: How do I fetch a single squad strike missions item by id?
  - id: getApiV1SquadStrikeMissionsItem
    intent: List squad strike missions items (v1)
    question: Which squad strike missions items exist in the v1 API?
  - id: getApiV1SquadStrikeMissionsItemById
    intent: Get a squad strike mission item
    question: How do I look up one squad strike mission item by its id?
  phrasing_ops: 4
  slug: gzw-data-squad-strike-missions-item-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Stock Adapters API from GZW Data API — 4 operation(s) for stock adapters.
  name: GZW Data API Stock Adapters API
  phrasing_intents:
  - id: getApiStockAdapters
    intent: List stock adapters (v1)
    question: Which stock adapters are available in the v1 API?
  - id: getApiStockAdaptersById
    intent: Get one stock adapter (v1)
    question: How do I fetch a single stock adapter by id on v1?
  - id: getApiV1StockAdapters
    intent: List stock adapters
    question: What stock adapters are available for trading?
  - id: getApiV1StockAdaptersById
    intent: Get one stock adapter by id (v1)
    question: How can I pull up the details of one specific stock adapter by its id in the v1 API?
  phrasing_ops: 4
  slug: gzw-data-stock-adapters-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Stocks API from GZW Data API — 4 operation(s) for stocks.
  name: GZW Data API Stocks API
  phrasing_intents:
  - id: getApiStocks
    intent: List the stocks endpoint
    question: Which endpoint returns the full list of stocks?
  - id: getApiStocksById
    intent: Get one stock record
    question: How do I fetch a single stock by its id?
  - id: getApiV1Stocks
    intent: List stocks via the v1 endpoint
    question: What does the v1 stocks endpoint return?
  - id: getApiV1StocksById
    intent: Get one stock via the v1 endpoint
    question: How do I fetch a single stock with the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-stocks-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Suppressors API from GZW Data API — 4 operation(s) for suppressors.
  name: GZW Data API Suppressors API
  phrasing_intents:
  - id: getApiSuppressors
    intent: List suppressors (v0)
    question: What suppressors are available in the v0 suppressors list?
  - id: getApiSuppressorsById
    intent: Get one suppressor (v0)
    question: How do I look up a single suppressor by id on the v0 endpoint?
  - id: getApiV1Suppressors
    intent: List suppressors (v1)
    question: Which suppressors exist in the v1 suppressors list?
  - id: getApiV1SuppressorsById
    intent: Get one suppressor (v1)
    question: How do I fetch a single suppressor by id on the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-suppressors-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Tactical Devices API from GZW Data API — 4 operation(s) for tactical devices.
  name: GZW Data API Tactical Devices API
  phrasing_intents:
  - id: getApiTacticalDevices
    intent: List tactical devices (v1)
    question: What tactical devices are available in the v1 tactical_devices list?
  - id: getApiTacticalDevicesById
    intent: Get a tactical device (v1)
    question: How do I look up one tactical device by id on v1?
  - id: getApiV1TacticalDevices
    intent: List tactical devices (v2)
    question: Which tactical devices are in the v2 tactical_devices list?
  - id: getApiV1TacticalDevicesById
    intent: Get a tactical device (v2)
    question: How do I fetch one tactical device by id on v2?
  phrasing_ops: 4
  slug: gzw-data-tactical-devices-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Task Items API from GZW Data API — 4 operation(s) for task items.
  name: GZW Data API Task Items API
  phrasing_intents:
  - id: getApiTaskItems
    intent: List task items (v1)
    question: What task items are in the v1 task_items list?
  - id: getApiTaskItemsById
    intent: Get a task item (v1)
    question: How do I fetch one task item by id on v1?
  - id: getApiV1TaskItems
    intent: List task items (v2)
    question: What task items are in the v2 task_items list?
  - id: getApiV1TaskItemsById
    intent: Get a task item (v2)
    question: How do I fetch one task item by id on v2?
  phrasing_ops: 4
  slug: gzw-data-task-items-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Tasks API from GZW Data API — 4 operation(s) for tasks.
  name: GZW Data API Tasks API
  phrasing_intents:
  - id: getApiTasks
    intent: List tasks via the v2 API
    question: What tasks are available through the v2 API?
  - id: getApiTasksById
    intent: Get one task via the v2 API
    question: Can I fetch a single task by id with the v2 API?
  - id: getApiV1Tasks
    intent: List tasks via the v1 API
    question: What tasks does the v1 API return?
  - id: getApiV1TasksById
    intent: Get one task via the v1 API
    question: Can I fetch a single task by id with the v1 API?
  phrasing_ops: 4
  slug: gzw-data-tasks-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Throwables API from GZW Data API — 4 operation(s) for throwables.
  name: GZW Data API Throwables API
  phrasing_intents:
  - id: getApiThrowables
    intent: List the game's throwable items
    question: What throwable weapons are in the game?
  - id: getApiThrowablesById
    intent: Get one throwable by id
    question: What are the stats of a specific throwable?
  - id: getApiV1Throwables
    intent: List throwables via the v1 endpoint
    question: Is there a v1 endpoint for the throwables list?
  - id: getApiV1ThrowablesById
    intent: Get one throwable via the v1 endpoint
    question: Can I fetch a single throwable through the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-throwables-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Tools API from GZW Data API — 4 operation(s) for tools.
  name: GZW Data API Tools API
  phrasing_intents:
  - id: getApiTools
    intent: List the tools API
    question: What does the tools endpoint return?
  - id: getApiToolsById
    intent: Get a tool by id
    question: How do I look up one tool by its id?
  - id: getApiV1Tools
    intent: List the tools data
    question: What tools are available for my game?
  - id: getApiV1ToolsById
    intent: Get a v1 tool by id
    question: How do I fetch one v1 tool by id?
  phrasing_ops: 4
  slug: gzw-data-tools-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Trousers API from GZW Data API — 4 operation(s) for trousers.
  name: GZW Data API Trousers API
  phrasing_intents:
  - id: getApiTrousers
    intent: List trousers records (legacy path)
    question: What trousers records are in the legacy trousers endpoint?
  - id: getApiTrousersById
    intent: Get one trousers record (legacy path)
    question: How do I fetch a single trousers record by id on the legacy path?
  - id: getApiV1Trousers
    intent: List trousers records (v1 path)
    question: What trousers records are in the v1 trousers endpoint?
  - id: getApiV1TrousersById
    intent: Look up a single trousers record
    question: What does one trousers record contain?
  phrasing_ops: 4
  slug: gzw-data-trousers-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Upcoming Content API from GZW Data API — 4 operation(s) for upcoming content.
  name: GZW Data API Upcoming Content API
  phrasing_intents:
  - id: getApiUpcomingContent
    intent: List upcoming content (v1)
    question: What new content is coming up in the game?
  - id: getApiUpcomingContentById
    intent: Get one upcoming content item
    question: What does a specific upcoming content item describe?
  - id: getApiV1UpcomingContent
    intent: List upcoming content (v1)
    question: Is there a v1 endpoint for upcoming content?
  - id: getApiV1UpcomingContentById
    intent: Get one upcoming content record by id
    question: What are the details of a single upcoming game content entry through the v1 endpoint?
  phrasing_ops: 4
  slug: gzw-data-upcoming-content-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Upper Receivers API from GZW Data API — 4 operation(s) for upper receivers.
  name: GZW Data API Upper Receivers API
  phrasing_intents:
  - id: getApiUpperReceivers
    intent: List upper receivers (v1)
    question: What upper receivers are currently in the game?
  - id: getApiUpperReceiversById
    intent: Get one upper receiver (v1)
    question: What are the details of a single upper receiver?
  - id: getApiV1UpperReceivers
    intent: List upper receivers (v2)
    question: Which upper receivers exist in the v2 API?
  - id: getApiV1UpperReceiversById
    intent: Get one upper receiver (v2)
    question: What does a single upper receiver record contain?
  phrasing_ops: 4
  slug: gzw-data-upper-receivers-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Valuables API from GZW Data API — 4 operation(s) for valuables.
  name: GZW Data API Valuables API
  phrasing_intents:
  - id: getApiValuables
    intent: List valuables (v1)
    question: What valuables are available in the v1 API?
  - id: getApiValuablesById
    intent: Get one valuables record (v1)
    question: How do I look up a single valuables item by id in v1?
  - id: getApiV1Valuables
    intent: List valuables (v1)
    question: Which valuables does the v1 API return?
  - id: getApiV1ValuablesById
    intent: Get one valuables record (v1)
    question: How do I fetch a single valuables item by id in v1?
  phrasing_ops: 4
  slug: gzw-data-valuables-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Vendors API from GZW Data API — 4 operation(s) for vendors.
  name: GZW Data API Vendors API
  phrasing_intents:
  - id: getApiVendors
    intent: List vendors (v1)
    question: Which vendors are available in the v1 API?
  - id: getApiVendorsById
    intent: Get one vendor (v1)
    question: How do I fetch a single vendor by id in the v1 API?
  - id: getApiV1Vendors
    intent: List vendors
    question: Where can I get the list of vendors in the game?
  - id: getApiV1VendorsById
    intent: Get a vendor
    question: How do I look up one vendor by its ID?
  phrasing_ops: 4
  slug: gzw-data-vendors-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Vests API from GZW Data API — 4 operation(s) for vests.
  name: GZW Data API Vests API
  phrasing_intents:
  - id: getApiVests
    intent: List the old vests data
    question: What vests data is in the old API?
  - id: getApiVestsById
    intent: Get one old vests record
    question: How do I look up a single vests record by id in the old API?
  - id: getApiV1Vests
    intent: List the current vests data
    question: What vests data is in the current API?
  - id: getApiV1VestsById
    intent: Get a vest record
    question: What stats and details does a specific vest have?
  phrasing_ops: 4
  slug: gzw-data-vests-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Vices API from GZW Data API — 4 operation(s) for vices.
  name: GZW Data API Vices API
  phrasing_intents:
  - id: getApiVices
    intent: List vices (v1.0)
    question: What vices are in the v1.0 API?
  - id: getApiVicesById
    intent: Get one vices record (v1.0)
    question: How do I fetch a single vices record by id in v1.0?
  - id: getApiV1Vices
    intent: List vices (v1.1)
    question: What vices are in the v1.1 API?
  - id: getApiV1VicesById
    intent: Look up one vice record
    question: What does a particular vice record contain?
  phrasing_ops: 4
  slug: gzw-data-vices-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Weapon Parts API from GZW Data API — 2 operation(s) for weapon parts.
  name: GZW Data API Weapon Parts API
  phrasing_intents:
  - id: getApiWeaponParts
    intent: List weapon parts (combined endpoint)
    question: Can I get all weapon parts through the combined endpoint?
  - id: getApiV1WeaponParts
    intent: List weapon parts (v1 endpoint)
    question: Can I get weapon parts through the v1 endpoint?
  phrasing_ops: 2
  slug: gzw-data-weapon-parts-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Weapons API from GZW Data API — 4 operation(s) for weapons.
  name: GZW Data API Weapons API
  phrasing_intents:
  - id: getApiWeapons
    intent: List weapons (v1)
    question: What weapons are available in the v1 weapons list?
  - id: getApiWeaponsById
    intent: Get one weapon (v1)
    question: How do I look up a single weapon by id on v1?
  - id: getApiV1Weapons
    intent: List weapons (v2)
    question: What weapons are in the v2 weapons catalog?
  - id: getApiV1WeaponsById
    intent: Get one weapon (v2)
    question: How do I fetch a single weapon by id on v2?
  phrasing_ops: 4
  slug: gzw-data-weapons-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Workshop Supplies API from GZW Data API — 4 operation(s) for workshop supplies.
  name: GZW Data API Workshop Supplies API
  phrasing_intents:
  - id: getApiWorkshopSupplies
    intent: List workshop supplies (legacy)
    question: What supplies are available for workshop kits?
  - id: getApiWorkshopSuppliesById
    intent: Get one workshop supply (legacy)
    question: How do I look up a single supply item by id on the legacy path?
  - id: getApiV1WorkshopSupplies
    intent: List workshop supplies
    question: Which equipment is available for workshop training?
  - id: getApiV1WorkshopSuppliesById
    intent: Get one workshop supply (v1)
    question: How do I fetch a single supply item by id on the v1 path?
  phrasing_ops: 4
  slug: gzw-data-workshop-supplies-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Changes API from GZW Data API — 2 operation(s) for changes.
  name: GZW Data API Changes API
  phrasing_intents:
  - id: getApiChanges
    intent: Get changes since the latest snapshot
    question: What has changed since my last dataset snapshot?
  - id: getApiV1Changes
    intent: Get changes since my latest snapshot
    question: What changed in the game data since I last pulled a snapshot?
  phrasing_ops: 2
  slug: gzw-data-changes-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  description: The Schema API from GZW Data API — 2 operation(s) for schema.
  name: GZW Data API Schema API
  phrasing_intents:
  - id: getApiSchemaByDataset
    intent: Get the schema for a dataset (v1)
    question: What does the v1 schema look like for a dataset?
  - id: getApiV1SchemaByDataset
    intent: Get the v1 schema for a dataset
    question: Can I fetch the v1 schema of a dataset?
  phrasing_ops: 2
  slug: gzw-data-schema-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  description: The Search API from GZW Data API — 2 operation(s) for search.
  name: GZW Data API Search API
  phrasing_intents:
  - id: getApiSearch
    intent: Search records across datasets
    question: How do I search records across all datasets?
  - id: getApiV1Search
    intent: Search records via the v1 endpoint
    question: Is there a v1 endpoint for searching records?
  phrasing_ops: 2
  slug: gzw-data-search-api
- baseURL: https://gzw-data.dev/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Version API from GZW Data API — 2 operation(s) for version.
  name: GZW Data API Version API
  phrasing_intents:
  - id: getApiVersion
    intent: Get the current API and dataset version
    question: Which version of the API and dataset is the current endpoint on?
  - id: getApiV1Version
    intent: Get API v1 and dataset version
    question: What version of API v1 and the dataset does the v1 endpoint report?
  phrasing_ops: 2
  slug: gzw-data-version-api
artifact_total: 211
common:
- group: other
  href: https://artifacts.apis.io/gzw-data/capabilities/gzw-data-capability-edges.yml
  title: GZW Data API Business Capability Map
  type: CapabilityMap
  url: capabilities/gzw-data-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://gzw-data.dev/
- group: design
  href: https://artifacts.apis.io/gzw-data/vocabulary/gzw-data-vocabulary.yml
  title: Field vocabulary derived from the 85 published dataset schemas
  type: Vocabulary
  url: vocabulary/gzw-data-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gzw-data/rules/gzw-data-spectral.yaml
  title: Spectral ruleset written against this provider's own contract gaps
  type: SpectralRules
  url: rules/gzw-data-spectral.yaml
- group: start
  href: https://artifacts.apis.io/gzw-data/sandbox/gzw-data-sandbox.yml
  title: Sandbox posture — no test credentials exist; production is the safe environment
  type: Sandbox
  url: sandbox/gzw-data-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/gzw-data/well-known/gzw-data-well-known.yml
  title: /.well-known/ discovery probe (security.txt served, everything else 404)
  type: WellKnown
  url: well-known/gzw-data-well-known.yml
- group: auth
  title: RFC 9116 security.txt
  type: SecurityTxt
  url: https://gzw-data.dev/.well-known/security.txt
- group: auth
  title: Security Policy (vulnerability disclosure)
  type: Security
  url: https://github.com/ZoniBoy00/gzw-data/blob/main/SECURITY.md
- group: operate
  href: https://artifacts.apis.io/gzw-data/changelog/gzw-data-changelog.yml
  title: Snapshot version + dataset change feed
  type: ChangeLog
  url: changelog/gzw-data-changelog.yml
- group: build
  href: https://artifacts.apis.io/gzw-data/examples/_index.yml
  title: Captured live request/response examples
  type: Examples
  url: examples/_index.yml
- group: docs
  href: https://artifacts.apis.io/gzw-data/json-schema/_index.yml
  title: JSON Schema 2020-12 per dataset, derived from components.schemas
  type: JSONSchema
  url: json-schema/_index.yml
- group: agent
  href: https://artifacts.apis.io/gzw-data/llms/gzw-data-llms.txt
  title: Provider-published llms.txt (verbatim)
  type: LLMsTxt
  url: llms/gzw-data-llms.txt
- group: other
  title: API Playground — run read-only requests without writing code
  type: Playground
  url: https://gzw-data.dev/playground/
- group: commercial
  title: Pricing block on the developer reference — free, no usage plan or account
  type: Pricing
  url: https://gzw-data.dev/docs/
- group: operate
  title: Feedback desk — bug, missing data, feature or API support
  type: HelpCenter
  url: https://gzw-data.dev/feedback/
- group: agent
  href: https://artifacts.apis.io/gzw-data/agentic-access/gzw-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gzw-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gzw-data/security/gzw-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gzw-data-vulnerability-disclosure.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ZoniBoy00/gzw-data/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/gzw-data/security/gzw-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gzw-data-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gzw-data.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://gzw-data.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://gzw-data.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://gzw-data.dev/docs/#quickstart
- group: start
  title: ''
  type: Console
  url: https://gzw-data.dev/#explorer
- group: operate
  title: ''
  type: Support
  url: https://github.com/ZoniBoy00/gzw-data/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZoniBoy00
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ZoniBoy00/gzw-data
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/ZoniBoy00/gzw-data-js/blob/main/ROADMAP.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gzw-data.dev/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gzw-data.dev/privacy-policy/
- group: build
  href: https://artifacts.apis.io/gzw-data/packages/gzw-data-packages.yml
  title: ''
  type: Packages
  url: packages/gzw-data-packages.yml
- group: build
  href: https://artifacts.apis.io/gzw-data/packages/gzw-data-packages.yml
  title: ''
  type: SDKs
  url: packages/gzw-data-packages.yml
- group: auth
  href: https://artifacts.apis.io/gzw-data/authentication/gzw-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gzw-data-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gzw-data/rate-limits/gzw-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gzw-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gzw-data/plans/gzw-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gzw-data-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gzw-data/errors/gzw-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gzw-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gzw-data/conventions/gzw-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gzw-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/gzw-data/lifecycle/gzw-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gzw-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gzw-data/conformance/gzw-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gzw-data-conformance.yml
- group: design
  href: https://artifacts.apis.io/gzw-data/data-model/gzw-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gzw-data-data-model.yml
- group: other
  href: https://artifacts.apis.io/gzw-data/overlays/gzw-data-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gzw-data-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gzw-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/gzw-data/terms/gzw-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gzw-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gzw-data/privacy/gzw-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gzw-data-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/gzw-data/data-license/gzw-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gzw-data-data-license.yml
created: '2026-08-26'
description: GZW Data is a free, fan-made, read-only REST API for Gray Zone Warfare game data, published by independent maintainer ZoniBoy00 and hosted on Vercel at gzw-data.dev. It exposes 85+ datasets auto-discovered from a wiki-scraped data directory - weapons, ammo, armor, magazines, attachments, tasks and missions, keys and keycards, loot containers, medical, provisions, gear and vendors - behind one uniform JSON envelope with equality filters, full-text search, sorting and page-number pagination. Three smart routes union related datasets (armor, weapon_parts, helmet_mods). There is no authentication, no account and no API key; access is governed by a best-effort limit of 100 requests per minute per IP with X-RateLimit-* headers. An OpenAPI 3.0.3 contract, an llms.txt and a zero-dependency TypeScript client on npm are published. Data is scraped weekly from the community GZW Fandom Wiki; the project is unofficial and not affiliated with the game's publisher.
examples:
- key_count: 4
  name: GZW Data API Changes Response
  slug: gzw-data-changes-response
- key_count: 4
  name: GZW Data API Error Endpoint Not Found
  slug: gzw-data-error-endpoint-not-found
- key_count: 4
  name: GZW Data API Error Record Not Found
  slug: gzw-data-error-record-not-found
- key_count: 4
  name: GZW Data API Health Response
  slug: gzw-data-health-response
- key_count: 4
  name: GZW Data API Item Context Response
  slug: gzw-data-item-context-response
- key_count: 4
  name: GZW Data API Metadata Registry Response
  slug: gzw-data-metadata-registry-response
- key_count: 9
  name: GZW Data API Paginated Response
  slug: gzw-data-paginated-response
- key_count: 4
  name: GZW Data API Record Response
  slug: gzw-data-record-response
- key_count: 4
  name: GZW Data API Schema Vendors Response
  slug: gzw-data-schema-vendors-response
- key_count: 4
  name: GZW Data API Schema Weapons Response
  slug: gzw-data-schema-weapons-response
- key_count: 4
  name: GZW Data API Search Response
  slug: gzw-data-search-response
- key_count: 4
  name: GZW Data API Version Response
  slug: gzw-data-version-response
finops:
- has_sources: true
  method: derived
  name: GZW Data API Finops
  primary_unit: ''
  service_category: ''
  slug: gzw-data-finops
  template: true
image: https://gzw-data.dev/assets/gzw-data-logo.png
json_schemas:
- name: ApiError
  property_count: 4
  slug: gzw-data-ApiError
- name: ApiErrorResponse
  property_count: 3
  slug: gzw-data-ApiErrorResponse
- name: Capabilities
  property_count: 4
  slug: gzw-data-Capabilities
- name: MetadataResponse
  property_count: 1
  slug: gzw-data-MetadataResponse
- name: ObjectResponse
  property_count: 6
  slug: gzw-data-ObjectResponse
- name: PaginatedResponse
  property_count: 6
  slug: gzw-data-PaginatedResponse
- name: RecordResponse
  property_count: 1
  slug: gzw-data-RecordResponse
- name: ammo
  property_count: 13
  slug: gzw-data-ammo
- name: apparel_items
  property_count: 3
  slug: gzw-data-apparel-items
- name: auxiliary
  property_count: 8
  slug: gzw-data-auxiliary
- name: backpacks
  property_count: 9
  slug: gzw-data-backpacks
- name: barrels
  property_count: 13
  slug: gzw-data-barrels
- name: belts
  property_count: 9
  slug: gzw-data-belts
- name: binoculars
  property_count: 7
  slug: gzw-data-binoculars
- name: boots
  property_count: 3
  slug: gzw-data-boots
- name: buffer_tubes
  property_count: 9
  slug: gzw-data-buffer-tubes
- name: charging_handle
  property_count: 9
  slug: gzw-data-charging-handle
- name: cleanup
  property_count: 10
  slug: gzw-data-cleanup
- name: collimators
  property_count: 11
  slug: gzw-data-collimators
- name: containers
  property_count: 13
  slug: gzw-data-containers
- name: contract
  property_count: 5
  slug: gzw-data-contract
- name: contracts
  property_count: 5
  slug: gzw-data-contracts
- name: drinks
  property_count: 11
  slug: gzw-data-drinks
- name: electronics
  property_count: 8
  slug: gzw-data-electronics
- name: face_cover
  property_count: 8
  slug: gzw-data-face-cover
- name: food
  property_count: 21
  slug: gzw-data-food
- name: foregrips
  property_count: 11
  slug: gzw-data-foregrips
- name: front_iron_sights
  property_count: 11
  slug: gzw-data-front-iron-sights
- name: funds
  property_count: 7
  slug: gzw-data-funds
- name: gas_blocks
  property_count: 11
  slug: gzw-data-gas-blocks
- name: gear
  property_count: 9
  slug: gzw-data-gear
- name: glasses
  property_count: 9
  slug: gzw-data-glasses
- name: gloves
  property_count: 3
  slug: gzw-data-gloves
- name: handguards
  property_count: 14
  slug: gzw-data-handguards
- name: headsets
  property_count: 9
  slug: gzw-data-headsets
- name: helmet_mounts
  property_count: 7
  slug: gzw-data-helmet-mounts
- name: helmets
  property_count: 12
  slug: gzw-data-helmets
- name: hidden_task
  property_count: 6
  slug: gzw-data-hidden-task
- name: household_item
  property_count: 8
  slug: gzw-data-household-item
- name: intels
  property_count: 4
  slug: gzw-data-intels
- name: items
  property_count: 10
  slug: gzw-data-items
- name: jewellery
  property_count: 8
  slug: gzw-data-jewellery
- name: keycards
  property_count: 7
  slug: gzw-data-keycards
- name: keys
  property_count: 11
  slug: gzw-data-keys
- name: laboratory_supplies
  property_count: 8
  slug: gzw-data-laboratory-supplies
- name: lockboxes
  property_count: 8
  slug: gzw-data-lockboxes
- name: loot_container
  property_count: 6
  slug: gzw-data-loot-container
- name: loot_containers
  property_count: 5
  slug: gzw-data-loot-containers
- name: loot_items
  property_count: 5
  slug: gzw-data-loot-items
- name: magazines
  property_count: 13
  slug: gzw-data-magazines
- name: main_task
  property_count: 6
  slug: gzw-data-main-task
- name: medical
  property_count: 12
  slug: gzw-data-medical
- name: military_equipment
  property_count: 7
  slug: gzw-data-military-equipment
- name: military_material
  property_count: 7
  slug: gzw-data-military-material
- name: mortar_rounds
  property_count: 9
  slug: gzw-data-mortar-rounds
- name: mounts
  property_count: 8
  slug: gzw-data-mounts
- name: muzzle_devices
  property_count: 10
  slug: gzw-data-muzzle-devices
- name: night_vision
  property_count: 13
  slug: gzw-data-night-vision
- name: paper
  property_count: 3
  slug: gzw-data-paper
- name: pistol_grips
  property_count: 13
  slug: gzw-data-pistol-grips
- name: plate_carrier
  property_count: 8
  slug: gzw-data-plate-carrier
- name: plate_carriers
  property_count: 13
  slug: gzw-data-plate-carriers
- name: provisions
  property_count: 6
  slug: gzw-data-provisions
- name: reading_intel
  property_count: 4
  slug: gzw-data-reading-intel
- name: rear_iron_sights
  property_count: 11
  slug: gzw-data-rear-iron-sights
- name: removed_content
  property_count: 10
  slug: gzw-data-removed-content
- name: repair_kits
  property_count: 12
  slug: gzw-data-repair-kits
- name: rigs
  property_count: 10
  slug: gzw-data-rigs
- name: scopes
  property_count: 14
  slug: gzw-data-scopes
- name: shirts
  property_count: 3
  slug: gzw-data-shirts
- name: side_task
  property_count: 8
  slug: gzw-data-side-task
- name: slides
  property_count: 10
  slug: gzw-data-slides
- name: squad_strike_missions_item
  property_count: 5
  slug: gzw-data-squad-strike-missions-item
- name: squad_strike_missions
  property_count: 5
  slug: gzw-data-squad-strike-missions
- name: stock_adapters
  property_count: 9
  slug: gzw-data-stock-adapters
- name: stocks
  property_count: 13
  slug: gzw-data-stocks
- name: suppressors
  property_count: 17
  slug: gzw-data-suppressors
- name: tactical_devices
  property_count: 10
  slug: gzw-data-tactical-devices
- name: task_items
  property_count: 7
  slug: gzw-data-task-items
- name: tasks
  property_count: 9
  slug: gzw-data-tasks
- name: throwables
  property_count: 13
  slug: gzw-data-throwables
- name: tools
  property_count: 9
  slug: gzw-data-tools
- name: trousers
  property_count: 3
  slug: gzw-data-trousers
- name: upcoming_content
  property_count: 19
  slug: gzw-data-upcoming-content
- name: upper_receivers
  property_count: 9
  slug: gzw-data-upper-receivers
- name: valuables
  property_count: 6
  slug: gzw-data-valuables
- name: vendors
  property_count: 5
  slug: gzw-data-vendors
- name: vests
  property_count: 11
  slug: gzw-data-vests
- name: vices
  property_count: 8
  slug: gzw-data-vices
- name: weapon_parts
  property_count: 8
  slug: gzw-data-weapon-parts
- name: weapons
  property_count: 22
  slug: gzw-data-weapons
- name: workshop_supplies
  property_count: 8
  slug: gzw-data-workshop-supplies
layout: provider
modified: '2026-09-03'
name: GZW Data API
nav: Providers
network: true
overview: 'GZW Data API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 95 APIs, including Ammo API, Apparel Items API, Armor API, and 92 more. Tagged areas include Gaming, Video Games, Gray Zone Warfare, Game Data, and Developer Tools.


  The GZW Data API catalog on APIs.io includes 1 Spectral governance ruleset.


  GZW Data API''s developer surface includes sandbox, changelog, code examples, pricing, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: GZW Data API Plans Pricing
  plan_count: 1
  slug: gzw-data-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: GZW Data API Rate Limits
  slug: gzw-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: GZW Data API — spectral rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 4
    warn: 6
  slug: gzw-data-spectral
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    base: 55.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.62
  coverage:
    artifact_dirs: 36
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 65.7
    discoverability: 83.9
    operational_transparency: 52.4
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 95
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gzw-data/gzw-data-2026-09-02T145643.png
security:
- kind: authentication
  name: GZW Data API Authentication
  slug: gzw-data-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: GZW Data API Domain Security
  slug: gzw-data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GZW Data API Vulnerability Disclosure
  slug: gzw-data-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: gzw-data-browse-dataset
  slug: gzw-data-browse-dataset
  url: https://artifacts.apis.io/gzw-data/skills/gzw-data-browse-dataset.md
- name: gzw-data-check-freshness
  slug: gzw-data-check-freshness
  url: https://artifacts.apis.io/gzw-data/skills/gzw-data-check-freshness.md
- name: gzw-data-lookup-item
  slug: gzw-data-lookup-item
  url: https://artifacts.apis.io/gzw-data/skills/gzw-data-lookup-item.md
- name: gzw-data-track-data-changes
  slug: gzw-data-track-data-changes
  url: https://artifacts.apis.io/gzw-data/skills/gzw-data-track-data-changes.md
slug: gzw-data
tags:
- Gaming
- Video Games
- Gray Zone Warfare
- Game Data
- Developer Tools
- Open Data
- OpenAPI
- Weapons
- Missions
- Loot
- REST API
- Public APIs
- No Auth
- Read Only
- Community
website: https://gzw-data.dev/
---
