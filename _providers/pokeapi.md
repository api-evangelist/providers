---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PokéAPI Agentic Access
  operation_count: 86
  slug: pokeapi-agentic-access
  summary_line: 86 operations
api_count: 2
apis:
- description: The PokéAPI GraphQL beta exposes the same Pokémon dataset as the REST API through a single endpoint with field-level selection, joins, and filtering. It is well suited to clients that want to cherry-p
  name: PokéAPI GraphQL API (Beta)
  slug: pokeapi-graphql
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Berries, their flavors, and firmness ratings.
  name: PokéAPI Berries API
  phrasing_intents:
  - id: listBerries
    intent: List all berries
    question: Which berries exist in Pokémon?
  - id: getBerry
    intent: Get one berry by id or name
    question: What stats does a specific berry restore?
  - id: listBerryFirmnesses
    intent: List berry firmness categories
    question: What firmness categories do berries have, like soft or hard?
  - id: getBerryFirmness
    intent: Get one berry firmness category
    question: What does a particular firmness category mean for berries?
  - id: listBerryFlavors
    intent: List berry flavor categories
    question: Which flavor categories do berries belong to?
  - id: getBerryFlavor
    intent: Get one berry flavor category
    question: What does a particular berry flavor do to a Pokémon?
  - id: berry_list
    intent: List berries (v2 API)
    question: Which berries are available in the v2 API?
  - id: berry_retrieve
    intent: Get a berry (v2 API)
    question: What does a specific berry do in the v2 API?
  phrasing_ops: 12
  slug: pokeapi-berries-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Contest types, contest effects, and super-contest effects.
  name: PokéAPI Contests API
  phrasing_intents:
  - id: listContestTypes
    intent: List contest types
    question: What types of contests exist in Pokémon contests?
  - id: getContestType
    intent: Get a contest type (v2)
    question: How do I look up a contest type by its name?
  - id: getContestEffect
    intent: Get a contest effect (v2)
    question: What does a move's contest effect do in Pokémon contests?
  - id: getSuperContestEffect
    intent: Get a super contest effect (v2)
    question: What does a move's super contest effect do?
  - id: contest_type_list
    intent: List contest types (v1)
    question: Which contest types exist in the v1 API?
  - id: contest_type_retrieve
    intent: Get a contest type (v1)
    question: How do I look up a v1 contest type by id?
  - id: contest_effect_list
    intent: List contest move effects
    question: What do moves do in regular Pokémon contests?
  - id: contest_effect_retrieve
    intent: Get a contest effect (v1)
    question: How do I look up a v1 contest effect by id?
  phrasing_ops: 10
  slug: pokeapi-contests-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Encounter methods, conditions, and condition values used in the wild.
  name: PokéAPI Encounters API
  phrasing_intents:
  - id: listEncounterMethods
    intent: List Pokémon encounter methods
    question: Which methods, like on foot or in a cave, can Pokémon be encountered in?
  - id: getEncounterMethod
    intent: Get an encounter method (v2)
    question: What does a specific encounter method do, like walking in tall grass?
  - id: listEncounterConditions
    intent: List encounter conditions
    question: What weather or terrain conditions affect Pokémon encounters?
  - id: getEncounterCondition
    intent: Get an encounter condition (v2)
    question: What does a specific encounter condition mean, like day or night?
  - id: listEncounterConditionValues
    intent: List encounter condition values
    question: What values does each encounter condition take?
  - id: getEncounterConditionValue
    intent: Get an encounter condition value (v2)
    question: What does a specific encounter condition value mean, like night?
  - id: encounter_method_list
    intent: List encounter methods (v2)
    question: Which methods can a player use to encounter Pokémon in the wild, like walking in tall grass?
  - id: encounter_method_retrieve
    intent: Get an encounter method (v2)
    question: What does a specific encounter method do, like walking in tall grass?
  phrasing_ops: 13
  slug: pokeapi-encounters-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Evolution chains and the triggers that drive them.
  name: PokéAPI Evolution API
  phrasing_intents:
  - id: getEvolutionChain
    intent: Get a Pokémon evolution chain
    question: How do I see the full evolution line of a Pokémon?
  - id: listEvolutionTriggers
    intent: List Pokémon evolution triggers
    question: What events cause Pokémon to evolve?
  - id: getEvolutionTrigger
    intent: Get one Pokémon evolution trigger
    question: How do I look up a single evolution trigger by id or name?
  - id: evolution_chain_list
    intent: List Pokémon evolution chains
    question: What are the family tree chains for Pokémon evolutions?
  - id: evolution_chain_retrieve
    intent: Get an evolution chain (v2)
    question: How do I fetch one evolution chain through the v2 API?
  - id: evolution_trigger_list
    intent: List evolution triggers (v2)
    question: How do I list evolution triggers through the v2 API?
  - id: evolution_trigger_retrieve
    intent: Get an evolution trigger (v2)
    question: How do I fetch one evolution trigger through the v2 API?
  - id: evolution_variable_list
    intent: List evolution variables (v2)
    question: What variables are used in form-branching evolutions?
  phrasing_ops: 9
  slug: pokeapi-evolution-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 4
  description: Generations, Pokédexes, individual versions, and version groups.
  name: PokéAPI Games API
  phrasing_intents:
  - id: listGenerations
    intent: List Pokémon generations
    question: Which Pokémon generations exist in the games?
  - id: getGeneration
    intent: Get a Pokémon generation
    question: What does a specific generation include?
  - id: listPokedexes
    intent: List Pokédexes
    question: Which Pokédexes are available?
  - id: getPokedex
    intent: Get a Pokédex
    question: What does a specific Pokédex contain?
  - id: listVersions
    intent: List game versions
    question: Which game versions exist?
  - id: getVersion
    intent: Get a game version
    question: What does a specific game version include?
  - id: listVersionGroups
    intent: List version groups
    question: Which version groups exist?
  - id: getVersionGroup
    intent: Get a version group
    question: What does a specific version group contain?
  phrasing_ops: 16
  slug: pokeapi-games-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 5
  description: Items, item attributes, categories, fling effects, and bag pockets.
  name: PokéAPI Items API
  phrasing_intents:
  - id: listItems
    intent: List Pokémon items
    question: What items appear in Pokémon games?
  - id: getItem
    intent: Get an item (v2)
    question: What does a specific item do in the Pokémon games?
  - id: listItemAttributes
    intent: List item attributes
    question: What attributes can items have?
  - id: getItemAttribute
    intent: Get an item attribute (v2)
    question: What does a particular item attribute mean?
  - id: listItemCategories
    intent: List item categories
    question: How are items grouped into categories?
  - id: getItemCategory
    intent: Get an item category (v2)
    question: Where does a given item category place items in the bag?
  - id: listItemFlingEffects
    intent: List item fling effects
    question: What fling effect does a held item have?
  - id: getItemFlingEffect
    intent: Get an item fling effect (v2)
    question: What fling effect does a specific item have?
  phrasing_ops: 22
  slug: pokeapi-items-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 4
  description: Locations, location areas, Pal Park areas, and regions.
  name: PokéAPI Locations API
  phrasing_intents:
  - id: listLocations
    intent: List regions and areas where Pokémon can be found
    question: Which regions and areas can Pokémon be encountered in?
  - id: getLocation
    intent: Get a location by id or name
    question: How do I look up a location by its name?
  - id: listLocationAreas
    intent: List location areas
    question: What location areas exist in the Pokémon world?
  - id: getLocationArea
    intent: Get a location area by id or name
    question: How do I look up a location area by name?
  - id: listPalParkAreas
    intent: List Pal Park areas
    question: Which Pal Park areas are there?
  - id: getPalParkArea
    intent: Get a Pal Park area by id or name
    question: How do I look up a Pal Park area by name?
  - id: listRegions
    intent: List regions
    question: Which regions are there in the Pokémon world?
  - id: getRegion
    intent: Get a region by id or name
    question: How do I look up a region by name?
  phrasing_ops: 8
  slug: pokeapi-locations-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Items that teach moves to Pokémon (TMs and HMs).
  name: PokéAPI Machines API
  phrasing_intents:
  - id: listMachines
    intent: List TM and HM machines
    question: Which TM and HM machines exist in Pokémon?
  - id: getMachine
    intent: Get a machine by id
    question: What move does a specific machine teach?
  - id: machine_list
    intent: List machines (v2)
    question: Which move machines are in the v2 API?
  - id: machine_retrieve
    intent: Get a TM or HM machine
    question: Which move does a TM teach?
  phrasing_ops: 4
  slug: pokeapi-machines-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 7
  description: Moves, ailments, battle styles, categories, damage classes, learn methods, and targets.
  name: PokéAPI Moves API
  phrasing_intents:
  - id: listMoves
    intent: List Pokémon moves
    question: What are all the moves a Pokémon can learn?
  - id: getMove
    intent: Get a Pokémon move
    question: What does a specific move do, like Flamethrower?
  - id: listMoveAilments
    intent: List status ailments moves cause
    question: Which ailments can a move inflict on a Pokémon?
  - id: getMoveAilment
    intent: Get a move ailment
    question: What does a particular ailment, like paralysis, do?
  - id: listMoveBattleStyles
    intent: List move battle styles
    question: What battle styles exist for moves?
  - id: getMoveBattleStyle
    intent: Get a move battle style
    question: What does a specific battle style, like high critical hit, mean?
  - id: listMoveCategories
    intent: List move categories
    question: What categories group Pokémon moves?
  - id: getMoveCategory
    intent: Get a move category
    question: What does a particular move category, like special, mean?
  phrasing_ops: 26
  slug: pokeapi-moves-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Cross-cutting utility resources such as supported languages.
  name: PokéAPI Utility API
  phrasing_intents:
  - id: listLanguages
    intent: List the languages Pokémon species are described in
    question: What languages are Pokémon species available in?
  - id: getLanguage
    intent: Get a supported language
    question: How do I look up a supported language by its id or name?
  - id: meta_retrieve
    intent: Get API metadata
    question: What git commit hash and deploy date does the current API version have?
  - id: language_list
    intent: List languages for translations
    question: What languages are available for translating API resource information?
  - id: language_retrieve
    intent: Get a translation language
    question: How do I fetch one language for translating API resources?
  phrasing_ops: 5
  slug: pokeapi-utility-api
- baseURL: https://pokeapi.co/api/v2
  baseurl_source: declared
  description: Pokémon, species, abilities, types, stats, natures, egg groups, growth rates, genders, characteristics, and Pokéathlon stats.
  name: PokéAPI Pokémon API
  phrasing_intents:
  - id: listAbilities
    intent: List Pokémon abilities
    question: What abilities can Pokémon have in Pokémon?
  - id: getAbility
    intent: Get a Pokémon ability
    question: How do I look up one Pokémon ability by id or name?
  - id: listCharacteristics
    intent: List Pokémon characteristics
    question: What characteristics define Pokémon?
  - id: getCharacteristic
    intent: Get a Pokémon characteristic
    question: How do I look up one Pokémon characteristic by id?
  - id: listEggGroups
    intent: List Pokémon egg groups
    question: Which egg groups exist for breeding Pokémon?
  - id: getEggGroup
    intent: Get a Pokémon egg group
    question: How do I look up one Pokémon egg group by id or name?
  - id: listGenders
    intent: List Pokémon gender designations
    question: What gender designations exist for Pokémon?
  - id: getGender
    intent: Get a Pokémon gender designation
    question: How do I look up one Pokémon gender by id or name?
  phrasing_ops: 55
  slug: pokeapi-pokemon-api
- baseURL: https://pokeapi.co
  baseurl_source: declared
  description: Locations that can be visited within the games. Locations make up sizable portions of regions, like cities or routes.
  name: PokéAPI Location API
  phrasing_intents:
  - id: location_list
    intent: List locations
    question: Which cities and routes can I visit in the Pokémon games?
  - id: location_retrieve
    intent: Get a location
    question: What is the name and description of a specific location?
  - id: location_area_list
    intent: List location areas
    question: What are the location areas where Pokémon can be encountered?
  - id: location_area_retrieve
    intent: Get a location area
    question: What Pokémon can I encounter in a specific location area?
  - id: pal_park_area_list
    intent: List Pal Park areas
    question: Which areas group Pokémon encounters in Pal Park?
  - id: pal_park_area_retrieve
    intent: Get a Pal Park area
    question: What Pokémon can I catch in a specific Pal Park area?
  - id: region_list
    intent: List regions
    question: Which regions exist in the Pokémon world?
  - id: region_retrieve
    intent: Get a region
    question: What Pokémon species are found in a particular region?
  phrasing_ops: 8
  slug: pokeapi-location-api
- description: Hasura-powered GraphQL interface to the complete PokéAPI dataset, providing flexible queries over Pokémon species, moves, abilities, items, evolutions, encounters, and game version data via a single e
  name: PokéAPI GraphQL API
  slug: pokeapi-graphql-api
artifact_total: 224
collections:
- collection_type: open
  name: Poké Berries API
  slug: open-pokeapi-berries-api
- collection_type: open
  name: Poké Berries Contests API
  slug: open-pokeapi-contests-api
- collection_type: open
  name: Poké Berries Encounters API
  slug: open-pokeapi-encounters-api
- collection_type: open
  name: Poké Berries Evolution API
  slug: open-pokeapi-evolution-api
- collection_type: open
  name: Poké Berries Games API
  slug: open-pokeapi-games-api
- collection_type: open
  name: Poké Berries Items API
  slug: open-pokeapi-items-api
- collection_type: open
  name: Poké Berries Locations API
  slug: open-pokeapi-locations-api
- collection_type: open
  name: Poké Berries Machines API
  slug: open-pokeapi-machines-api
- collection_type: open
  name: Poké Berries Moves API
  slug: open-pokeapi-moves-api
- collection_type: open
  name: Poké Berries Pokémon API
  slug: open-pokeapi-pok-mon-api
- collection_type: open
  name: Poké Berries Utility API
  slug: open-pokeapi-utility-api
- collection_type: open
  name: PokéAPI
  slug: open-pokeapi
common:
- group: agent
  href: https://artifacts.apis.io/pokeapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pokeapi/finops/pokeapi-finops.yml
  title: ''
  type: FinOps
  url: finops/pokeapi-finops.yml
- group: design
  href: https://artifacts.apis.io/pokeapi/rules/pokeapi-rules.yml
  title: ''
  type: Spectral
  url: rules/pokeapi-rules.yml
- group: design
  href: https://artifacts.apis.io/pokeapi/rules/pokeapi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pokeapi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pokeapi/json-ld/pokeapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pokeapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/pokeapi/vocabulary/pokeapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pokeapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pokeapi/data-model/pokeapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pokeapi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pokeapi/authentication/pokeapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pokeapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/pokeapi/conformance/pokeapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pokeapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/pokeapi/hosts/pokeapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pokeapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/pokeapi/integrations/pokeapi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pokeapi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pokeapi/vendors/pokeapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pokeapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/pokeapi/packages/pokeapi-packages.yml
  title: ''
  type: Packages
  url: packages/pokeapi-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pokeapi.statuspage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.opencollective.com/
- group: other
  href: https://artifacts.apis.io/pokeapi/capabilities/pokeapi-capability-edges.yml
  title: PokéAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/pokeapi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pokeapi/plans/pokeapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pokeapi-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://pokeapi.co
- group: agent
  href: https://artifacts.apis.io/pokeapi/agentic-access/pokeapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pokeapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pokeapi/security/pokeapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pokeapi-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://pokeapi.co
- group: start
  title: ''
  type: GettingStarted
  url: https://pokeapi.co/docs/v2
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PokeAPI
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/PokeAPI/pokeapi
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/PokeAPI/pokeapi/blob/master/LICENSE.md
- group: commercial
  title: Open Collective (Donations)
  type: Pricing
  url: https://opencollective.com/pokeapi
- group: commercial
  title: GitHub Sponsors
  type: Pricing
  url: https://github.com/sponsors/PokeAPI
- group: company
  title: ''
  type: About
  url: https://pokeapi.co/about
- group: commercial
  title: Fair Use Policy
  type: TermsOfService
  url: https://pokeapi.co/docs/v2#fairuse
- group: operate
  title: Slack Community
  type: Support
  url: https://pokeapi.slack.com
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/pokeapi
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PokeAPI/pokeapi/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/PokeAPI/pokeapi/releases
- group: build
  title: Docker Image
  type: SDKs
  url: https://hub.docker.com/r/pokeapi/pokeapi
- group: build
  title: Pokémon Sprites (Static Assets)
  type: SDKs
  url: https://github.com/PokeAPI/sprites
- group: build
  title: Static API Data Dump + JSON Schema
  type: SDKs
  url: https://github.com/PokeAPI/api-data
- group: build
  title: ''
  type: Tools
  url: ''
- group: design
  title: PokéAPI Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/pokeapi/refs/heads/main/rules/pokeapi-rules.yml
- group: design
  title: PokéAPI Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/pokeapi/refs/heads/main/vocabulary/pokeapi-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/pokeapi/terms/pokeapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pokeapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pokeapi/eligibility/pokeapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pokeapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pokeapi/ai-preferences/pokeapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pokeapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pokeapi/data-license/pokeapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pokeapi-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pokeapi.co/docs/graphql
created: '2026-05-30'
description: PokéAPI (pokeapi.co) is a free, open-source RESTful and GraphQL API serving comprehensive Pokémon data — including Pokémon species, abilities, moves, items, types, locations, evolution chains, encounters, berries, contests, games, and machines. Built as an educational tool licensed under BSD-3-Clause, it is community-funded via Open Collective and GitHub Sponsors, requires no authentication, and is hosted with a fair-use policy encouraging clients to cache responses locally. The API powers tutorials, fan apps, machine-learning experiments, and game tooling worldwide and consistently serves one billion-plus requests per month.
examples:
- key_count: 8
  name: PokéAPI Ability Example
  slug: pokeapi-ability-example
- key_count: 1
  name: PokéAPI Api Resource Example
  slug: pokeapi-api-resource-example
- key_count: 4
  name: PokéAPI Api Resource List Example
  slug: pokeapi-api-resource-list-example
- key_count: 12
  name: PokéAPI Berry Example
  slug: pokeapi-berry-example
- key_count: 4
  name: PokéAPI Berry Firmness Example
  slug: pokeapi-berry-firmness-example
- key_count: 5
  name: PokéAPI Berry Flavor Example
  slug: pokeapi-berry-flavor-example
- key_count: 4
  name: PokéAPI Chain Link Example
  slug: pokeapi-chain-link-example
- key_count: 5
  name: PokéAPI Characteristic Example
  slug: pokeapi-characteristic-example
- key_count: 5
  name: PokéAPI Contest Effect Example
  slug: pokeapi-contest-effect-example
- key_count: 4
  name: PokéAPI Contest Type Example
  slug: pokeapi-contest-type-example
- key_count: 2
  name: PokéAPI Description Example
  slug: pokeapi-description-example
- key_count: 2
  name: PokéAPI Effect Example
  slug: pokeapi-effect-example
- key_count: 4
  name: PokéAPI Egg Group Example
  slug: pokeapi-egg-group-example
- key_count: 4
  name: PokéAPI Encounter Condition Example
  slug: pokeapi-encounter-condition-example
- key_count: 4
  name: PokéAPI Encounter Condition Value Example
  slug: pokeapi-encounter-condition-value-example
- key_count: 4
  name: PokéAPI Encounter Method Example
  slug: pokeapi-encounter-method-example
- key_count: 3
  name: PokéAPI Evolution Chain Example
  slug: pokeapi-evolution-chain-example
- key_count: 4
  name: PokéAPI Evolution Trigger Example
  slug: pokeapi-evolution-trigger-example
- key_count: 3
  name: PokéAPI Flavor Text Example
  slug: pokeapi-flavor-text-example
- key_count: 4
  name: PokéAPI Gender Example
  slug: pokeapi-gender-example
- key_count: 9
  name: PokéAPI Generation Example
  slug: pokeapi-generation-example
- key_count: 6
  name: PokéAPI Growth Rate Example
  slug: pokeapi-growth-rate-example
- key_count: 5
  name: PokéAPI Item Attribute Example
  slug: pokeapi-item-attribute-example
- key_count: 5
  name: PokéAPI Item Category Example
  slug: pokeapi-item-category-example
- key_count: 13
  name: PokéAPI Item Example
  slug: pokeapi-item-example
- key_count: 4
  name: PokéAPI Item Fling Effect Example
  slug: pokeapi-item-fling-effect-example
- key_count: 4
  name: PokéAPI Item Pocket Example
  slug: pokeapi-item-pocket-example
- key_count: 6
  name: PokéAPI Language Example
  slug: pokeapi-language-example
- key_count: 2
  name: PokéAPI Location Area Encounter Example
  slug: pokeapi-location-area-encounter-example
- key_count: 7
  name: PokéAPI Location Area Example
  slug: pokeapi-location-area-example
- key_count: 6
  name: PokéAPI Location Example
  slug: pokeapi-location-example
- key_count: 4
  name: PokéAPI Machine Example
  slug: pokeapi-machine-example
- key_count: 4
  name: PokéAPI Move Ailment Example
  slug: pokeapi-move-ailment-example
- key_count: 3
  name: PokéAPI Move Battle Style Example
  slug: pokeapi-move-battle-style-example
- key_count: 4
  name: PokéAPI Move Category Example
  slug: pokeapi-move-category-example
- key_count: 5
  name: PokéAPI Move Damage Class Example
  slug: pokeapi-move-damage-class-example
- key_count: 18
  name: PokéAPI Move Example
  slug: pokeapi-move-example
- key_count: 5
  name: PokéAPI Move Learn Method Example
  slug: pokeapi-move-learn-method-example
- key_count: 5
  name: PokéAPI Move Target Example
  slug: pokeapi-move-target-example
- key_count: 2
  name: PokéAPI Name Example
  slug: pokeapi-name-example
- key_count: 2
  name: PokéAPI Named Api Resource Example
  slug: pokeapi-named-api-resource-example
- key_count: 4
  name: PokéAPI Named Api Resource List Example
  slug: pokeapi-named-api-resource-list-example
- key_count: 7
  name: PokéAPI Nature Example
  slug: pokeapi-nature-example
- key_count: 4
  name: PokéAPI Pal Park Area Example
  slug: pokeapi-pal-park-area-example
- key_count: 4
  name: PokéAPI Pokeathlon Stat Example
  slug: pokeapi-pokeathlon-stat-example
- key_count: 8
  name: PokéAPI Pokedex Example
  slug: pokeapi-pokedex-example
- key_count: 17
  name: PokéAPI Pokemon Example
  slug: pokeapi-pokemon-example
- key_count: 23
  name: PokéAPI Pokemon Species Example
  slug: pokeapi-pokemon-species-example
- key_count: 7
  name: PokéAPI Region Example
  slug: pokeapi-region-example
- key_count: 9
  name: PokéAPI Stat Example
  slug: pokeapi-stat-example
- key_count: 4
  name: PokéAPI Super Contest Effect Example
  slug: pokeapi-super-contest-effect-example
- key_count: 10
  name: PokéAPI Type Example
  slug: pokeapi-type-example
- key_count: 4
  name: PokéAPI Version Example
  slug: pokeapi-version-example
- key_count: 8
  name: PokéAPI Version Group Example
  slug: pokeapi-version-group-example
features:
- description: All endpoints are publicly accessible without API keys, tokens, or signup.
  name: No Authentication
- description: Choose REST under /api/v2 or GraphQL at beta.pokeapi.co/graphql/v1beta — same dataset, two access patterns.
  name: REST and GraphQL Interfaces
- description: Roughly 60 endpoints covering Pokémon, species, moves, abilities, items, berries, types, locations, encounters, evolution chains, contests, games, and machines.
  name: Comprehensive Pokémon Dataset
- description: Data spans every released generation of Pokémon games with version-specific and version-group-specific resource variants.
  name: Multi-Generation Coverage
- description: Names, flavor text, and descriptions are returned in multiple languages selectable via the Language utility resource.
  name: Multi-Language Localization
- description: Resources are immutable game data — responses are highly cacheable, and the fair-use policy actively encourages clients to cache locally.
  name: Cacheable Resources
- description: Companion sprites repo (PokeAPI/sprites) provides every official artwork, sprite, and shiny variant referenced by the REST responses.
  name: Pokémon Sprites Library
- description: PokeAPI/api-data publishes a static JSON snapshot of every resource for offline / build-time use cases.
  name: Static Data Dump
- description: Docker image, Kubernetes Kustomize manifests, and Firebase deployment scripts let teams run a private mirror.
  name: Self-Hostable
- description: Source code, sprites, GraphQL schema, and client wrappers are open source.
  name: Open Source (BSD-3-Clause)
finops:
- has_sources: true
  method: derived
  name: PokéAPI Finops
  primary_unit: donation
  service_category: ''
  slug: pokeapi-finops
  template: false
graphqls:
- description: The PokéAPI GraphQL endpoint is a Hasura-powered GraphQL interface over the complete PokéAPI Pokémon database. It exposes every table in the `pokemon_v2` schema as a top-level query, supporting filter
  name: PokéAPI GraphQL API
  slug: pokeapi-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pokeapi.png
integrations:
- description: Browser-friendly async JavaScript wrapper with built-in cache.
  name: pokeapi-js-wrapper
- description: Node.js / TypeScript promise-based client.
  name: pokedex-promise-v2
- description: Python 3 wrapper covering all v2 endpoints.
  name: pokebase
- description: Alternative Python wrapper for PokéAPI.
  name: pokepy
- description: Kotlin Multiplatform client for PokéAPI.
  name: pokekotlin
- description: Companion repo of sprite images served alongside REST responses.
  name: PokeAPI Sprites
- description: GitHub-hosted JSON snapshot for offline / build-time consumption.
  name: Static API Data Dump
- description: Numerous community MCP servers wrap PokéAPI as agent tools (poke-mcp, pokeapi-mcp-server, MCP_Pokemon, pokedex-mcp, etc.).
  name: Model Context Protocol Servers
json_schemas:
- name: Ability
  property_count: 8
  slug: pokeapi-ability
- name: APIResourceList
  property_count: 4
  slug: pokeapi-api-resource-list
- name: APIResource
  property_count: 1
  slug: pokeapi-api-resource
- name: APIResourceList
  property_count: 4
  slug: pokeapi-apiresource-list
- name: BerryFirmness
  property_count: 4
  slug: pokeapi-berry-firmness
- name: BerryFlavor
  property_count: 5
  slug: pokeapi-berry-flavor
- name: Berry
  property_count: 12
  slug: pokeapi-berry
- name: ChainLink
  property_count: 4
  slug: pokeapi-chain-link
- name: Characteristic
  property_count: 5
  slug: pokeapi-characteristic
- name: ContestEffect
  property_count: 5
  slug: pokeapi-contest-effect
- name: ContestType
  property_count: 4
  slug: pokeapi-contest-type
- name: Description
  property_count: 2
  slug: pokeapi-description
- name: Effect
  property_count: 2
  slug: pokeapi-effect
- name: EggGroup
  property_count: 4
  slug: pokeapi-egg-group
- name: EncounterCondition
  property_count: 4
  slug: pokeapi-encounter-condition
- name: EncounterConditionValue
  property_count: 4
  slug: pokeapi-encounter-condition-value
- name: EncounterMethod
  property_count: 4
  slug: pokeapi-encounter-method
- name: EvolutionChain
  property_count: 3
  slug: pokeapi-evolution-chain
- name: EvolutionTrigger
  property_count: 4
  slug: pokeapi-evolution-trigger
- name: FlavorText
  property_count: 3
  slug: pokeapi-flavor-text
- name: Gender
  property_count: 4
  slug: pokeapi-gender
- name: Generation
  property_count: 9
  slug: pokeapi-generation
- name: GrowthRate
  property_count: 6
  slug: pokeapi-growth-rate
- name: ItemAttribute
  property_count: 5
  slug: pokeapi-item-attribute
- name: ItemCategory
  property_count: 5
  slug: pokeapi-item-category
- name: ItemFlingEffect
  property_count: 4
  slug: pokeapi-item-fling-effect
- name: ItemPocket
  property_count: 4
  slug: pokeapi-item-pocket
- name: Item
  property_count: 13
  slug: pokeapi-item
- name: Language
  property_count: 6
  slug: pokeapi-language
- name: LocationAreaEncounter
  property_count: 2
  slug: pokeapi-location-area-encounter
- name: LocationArea
  property_count: 7
  slug: pokeapi-location-area
- name: Location
  property_count: 6
  slug: pokeapi-location
- name: Machine
  property_count: 4
  slug: pokeapi-machine
- name: MoveAilment
  property_count: 4
  slug: pokeapi-move-ailment
- name: MoveBattleStyle
  property_count: 3
  slug: pokeapi-move-battle-style
- name: MoveCategory
  property_count: 4
  slug: pokeapi-move-category
- name: MoveDamageClass
  property_count: 5
  slug: pokeapi-move-damage-class
- name: MoveLearnMethod
  property_count: 5
  slug: pokeapi-move-learn-method
- name: Move
  property_count: 18
  slug: pokeapi-move
- name: MoveTarget
  property_count: 5
  slug: pokeapi-move-target
- name: Name
  property_count: 2
  slug: pokeapi-name
- name: NamedAPIResourceList
  property_count: 4
  slug: pokeapi-named-api-resource-list
- name: NamedAPIResource
  property_count: 2
  slug: pokeapi-named-api-resource
- name: NamedAPIResourceList
  property_count: 4
  slug: pokeapi-named-apiresource-list
- name: Nature
  property_count: 7
  slug: pokeapi-nature
- name: PalParkArea
  property_count: 4
  slug: pokeapi-pal-park-area
- name: PokeathlonStat
  property_count: 4
  slug: pokeapi-pokeathlon-stat
- name: Pokedex
  property_count: 8
  slug: pokeapi-pokedex
- name: Pokemon
  property_count: 17
  slug: pokeapi-pokemon
- name: PokemonSpecies
  property_count: 23
  slug: pokeapi-pokemon-species
- name: Region
  property_count: 7
  slug: pokeapi-region
- name: Stat
  property_count: 9
  slug: pokeapi-stat
- name: SuperContestEffect
  property_count: 4
  slug: pokeapi-super-contest-effect
- name: Type
  property_count: 10
  slug: pokeapi-type
- name: VersionGroup
  property_count: 8
  slug: pokeapi-version-group
- name: Version
  property_count: 4
  slug: pokeapi-version
json_structures:
- name: PokéAPI Ability Structure
  property_count: 8
  slug: pokeapi-ability-structure
- name: PokéAPI Api Resource List Structure
  property_count: 4
  slug: pokeapi-api-resource-list-structure
- name: PokéAPI Api Resource Structure
  property_count: 1
  slug: pokeapi-api-resource-structure
- name: PokéAPI Berry Firmness Structure
  property_count: 4
  slug: pokeapi-berry-firmness-structure
- name: PokéAPI Berry Flavor Structure
  property_count: 5
  slug: pokeapi-berry-flavor-structure
- name: PokéAPI Berry Structure
  property_count: 12
  slug: pokeapi-berry-structure
- name: PokéAPI Chain Link Structure
  property_count: 4
  slug: pokeapi-chain-link-structure
- name: PokéAPI Characteristic Structure
  property_count: 5
  slug: pokeapi-characteristic-structure
- name: PokéAPI Contest Effect Structure
  property_count: 5
  slug: pokeapi-contest-effect-structure
- name: PokéAPI Contest Type Structure
  property_count: 4
  slug: pokeapi-contest-type-structure
- name: PokéAPI Description Structure
  property_count: 2
  slug: pokeapi-description-structure
- name: PokéAPI Effect Structure
  property_count: 2
  slug: pokeapi-effect-structure
- name: PokéAPI Egg Group Structure
  property_count: 4
  slug: pokeapi-egg-group-structure
- name: PokéAPI Encounter Condition Structure
  property_count: 4
  slug: pokeapi-encounter-condition-structure
- name: PokéAPI Encounter Condition Value Structure
  property_count: 4
  slug: pokeapi-encounter-condition-value-structure
- name: PokéAPI Encounter Method Structure
  property_count: 4
  slug: pokeapi-encounter-method-structure
- name: PokéAPI Evolution Chain Structure
  property_count: 3
  slug: pokeapi-evolution-chain-structure
- name: PokéAPI Evolution Trigger Structure
  property_count: 4
  slug: pokeapi-evolution-trigger-structure
- name: PokéAPI Flavor Text Structure
  property_count: 3
  slug: pokeapi-flavor-text-structure
- name: PokéAPI Gender Structure
  property_count: 4
  slug: pokeapi-gender-structure
- name: PokéAPI Generation Structure
  property_count: 9
  slug: pokeapi-generation-structure
- name: PokéAPI Growth Rate Structure
  property_count: 6
  slug: pokeapi-growth-rate-structure
- name: PokéAPI Item Attribute Structure
  property_count: 5
  slug: pokeapi-item-attribute-structure
- name: PokéAPI Item Category Structure
  property_count: 5
  slug: pokeapi-item-category-structure
- name: PokéAPI Item Fling Effect Structure
  property_count: 4
  slug: pokeapi-item-fling-effect-structure
- name: PokéAPI Item Pocket Structure
  property_count: 4
  slug: pokeapi-item-pocket-structure
- name: PokéAPI Item Structure
  property_count: 13
  slug: pokeapi-item-structure
- name: PokéAPI Language Structure
  property_count: 6
  slug: pokeapi-language-structure
- name: PokéAPI Location Area Encounter Structure
  property_count: 2
  slug: pokeapi-location-area-encounter-structure
- name: PokéAPI Location Area Structure
  property_count: 7
  slug: pokeapi-location-area-structure
- name: PokéAPI Location Structure
  property_count: 6
  slug: pokeapi-location-structure
- name: PokéAPI Machine Structure
  property_count: 4
  slug: pokeapi-machine-structure
- name: PokéAPI Move Ailment Structure
  property_count: 4
  slug: pokeapi-move-ailment-structure
- name: PokéAPI Move Battle Style Structure
  property_count: 3
  slug: pokeapi-move-battle-style-structure
- name: PokéAPI Move Category Structure
  property_count: 4
  slug: pokeapi-move-category-structure
- name: PokéAPI Move Damage Class Structure
  property_count: 5
  slug: pokeapi-move-damage-class-structure
- name: PokéAPI Move Learn Method Structure
  property_count: 5
  slug: pokeapi-move-learn-method-structure
- name: PokéAPI Move Structure
  property_count: 18
  slug: pokeapi-move-structure
- name: PokéAPI Move Target Structure
  property_count: 5
  slug: pokeapi-move-target-structure
- name: PokéAPI Name Structure
  property_count: 2
  slug: pokeapi-name-structure
- name: PokéAPI Named Api Resource List Structure
  property_count: 4
  slug: pokeapi-named-api-resource-list-structure
- name: PokéAPI Named Api Resource Structure
  property_count: 2
  slug: pokeapi-named-api-resource-structure
- name: PokéAPI Nature Structure
  property_count: 7
  slug: pokeapi-nature-structure
- name: PokéAPI Pal Park Area Structure
  property_count: 4
  slug: pokeapi-pal-park-area-structure
- name: PokéAPI Pokeathlon Stat Structure
  property_count: 4
  slug: pokeapi-pokeathlon-stat-structure
- name: PokéAPI Pokedex Structure
  property_count: 8
  slug: pokeapi-pokedex-structure
- name: PokéAPI Pokemon Species Structure
  property_count: 23
  slug: pokeapi-pokemon-species-structure
- name: PokéAPI Pokemon Structure
  property_count: 17
  slug: pokeapi-pokemon-structure
- name: PokéAPI Region Structure
  property_count: 7
  slug: pokeapi-region-structure
- name: PokéAPI Stat Structure
  property_count: 9
  slug: pokeapi-stat-structure
- name: PokéAPI Super Contest Effect Structure
  property_count: 4
  slug: pokeapi-super-contest-effect-structure
- name: PokéAPI Type Structure
  property_count: 10
  slug: pokeapi-type-structure
- name: PokéAPI Version Group Structure
  property_count: 8
  slug: pokeapi-version-group-structure
- name: PokéAPI Version Structure
  property_count: 4
  slug: pokeapi-version-structure
jsonld:
- class_count: 54
  name: Pokeapi Context
  property_count: 133
  slug: pokeapi-context
layout: provider
modified: '2026-09-16'
name: PokéAPI
nav: Providers
network: true
overview: 'PokéAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Berries API, Contests API, Encounters API, and 11 more. Tagged areas include Pokémon, Open Source, Open Data, REST, and GraphQL.


  The PokéAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  PokéAPI''s developer surface includes authentication, documentation, developer portal, getting-started guide, pricing, support, Stack Overflow tag, and 36 more developer resources.'
plans:
- name: PokéAPI Plans Pricing
  plan_count: 2
  slug: pokeapi-plans-pricing
- name: PokéAPI Price Estimates
  plan_count: 0
  slug: pokeapi-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PokéAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pokeapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 27
  extends: []
  name: PokéAPI API Rules
  rule_count: 27
  severity_counts:
    error: 8
    hint: 0
    info: 8
    warn: 11
  slug: pokeapi-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 52.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.1
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.0
    catalog_earned_first_party: 8.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 68.0
    developer_ergonomics: 59.8
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pokeapi/pokeapi-2026-06-20T191844.png
security:
- kind: authentication
  name: PokéAPI Authentication
  slug: pokeapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PokéAPI Domain Security
  slug: pokeapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pokeapi
tags:
- Pokémon
- Open Source
- Open Data
- REST
- GraphQL
- Gaming
- Educational
- Community
- Pokemon
- Hasura
- Developer Tools
use_cases:
- description: Build mobile, web, or desktop Pokédex applications that render species, abilities, moves, and sprites.
  name: Pokédex Apps
- description: Power competitive team-builder, damage-calculator, and battle-simulator tools with type matchups, base stats, and movesets.
  name: Team Builders and Battle Simulators
- description: PokéAPI is widely used in tutorials teaching REST, GraphQL, caching, pagination, and client-side data binding.
  name: Educational Coding Tutorials
- description: Researchers use the static dataset to train and benchmark recommendation, embedding, and image-classification models on Pokémon entities.
  name: Machine Learning Datasets
- description: A favorite first example for MCP servers, agent demos, and tool-use tutorials — the data is rich, recognizable, and unauthenticated.
  name: AI Assistant Demos
- description: Provide reference data for fan-built wikis, trading marketplaces, and card-collection trackers.
  name: Fan Wikis and Trading Apps
website: https://pokeapi.co
---
