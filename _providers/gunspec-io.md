---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: gunspec-io Agentic Access
  operation_count: 162
  slug: gunspec-io-agentic-access
  summary_line: 162 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'The authenticated account surface: your favorites, data reports, support tickets, webhook endpoints, and API usage. Requires an API key belonging to a user account.'
  name: gunspec-io Account API
  phrasing_intents:
  - id: listMyFavorites
    intent: List the firearms I have favorited
    question: Which guns have I favorited?
  - id: listMyFavoriteIds
    intent: List only the ids of my favorite firearms
    question: Can I get just the ids of the guns I favorited?
  - id: addMyFavorite
    intent: Add a firearm to my favorites
    question: How do I favorite a gun so it shows up in my favorites?
  - id: removeMyFavorite
    intent: Remove a firearm from my favorites
    question: How do I unfavorite a firearm?
  - id: listMyReports
    intent: List the data corrections I've submitted
    question: What data corrections have I reported on firearms?
  - id: createMyReport
    intent: Report a data error on a firearm
    question: How do I report a typo or outdated spec on a firearm?
  - id: listMyTickets
    intent: List my support tickets
    question: What support tickets have I opened?
  - id: createMyTicket
    intent: Open a support ticket
    question: How do I open a support ticket for a problem with my account?
  phrasing_ops: 18
  slug: gunspec-io-account-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Specific ammunition loads per caliber, with ballistics calculation and bullet diagrams
  name: gunspec-io Ammunition API
  phrasing_intents:
  - id: calculateFirearmBallistics
    intent: Compute muzzle performance for a firearm
    question: How do I get muzzle velocity and energy for a firearm with a given ammo load?
  - id: loadFirearm
    intent: Get the full trajectory profile for a firearm
    question: What does a bullet's trajectory look like out to 1000 meters for a specific firearm and ammo?
  - id: getCaliberAmmunition
    intent: List factory loads for a caliber
    question: Which factory ammunition loads are available in a given cartridge?
  - id: listAmmunition
    intent: Search ammunition loads across all calibers
    question: What ammunition loads are available in a particular caliber?
  - id: getAmmunition
    intent: Get one ammunition load's full specification
    question: What are the full specifications of a single ammunition load?
  - id: getAmmunitionBallistics
    intent: Compute a ballistic table for an ammunition load
    question: How does a bullet's velocity and energy change at specific distances?
  - id: getAmmunitionBulletSvg
    intent: Render a bullet cross-section diagram
    question: Can I get a scale SVG drawing of a bullet's cross-section?
  phrasing_ops: 7
  slug: gunspec-io-ammunition-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Ammunition calibers, cartridge specifications, comparison, and family relationships
  name: gunspec-io Calibers API
  phrasing_intents:
  - id: listCalibers
    intent: List cartridges with their specs
    question: What cartridges are in the database with their dimensional specs?
  - id: compareCalibers
    intent: Compare up to five cartridges side by side
    question: How do I compare the specs of several cartridges at once?
  - id: getCaliberBallistics
    intent: Get a cartridge's ballistic profile
    question: How does a cartridge perform at a given distance with its typical load?
  - id: getCaliber
    intent: Get a cartridge's full specification
    question: What are the full specs of a single cartridge?
  - id: getCaliberFirearms
    intent: List firearms chambered in a cartridge
    question: Which rifles and handguns are chambered in a given cartridge?
  - id: getCaliberParentChain
    intent: Walk a cartridge's parent lineage
    question: How was a cartridge derived from its parent and grandparent cartridges?
  - id: getCaliberFamily
    intent: Get a cartridge and its parent and siblings
    question: What cartridges share a parent with a given cartridge?
  phrasing_ops: 7
  slug: gunspec-io-calibers-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Firearm categories (pistol, rifle, shotgun, etc.)
  name: gunspec-io Categories API
  phrasing_intents:
  - id: listCategories
    intent: List firearm categories
    question: Which firearm categories contain at least one gun?
  - id: getCategoryFirearms
    intent: List firearms in a category
    question: What guns belong to a particular category?
  phrasing_ops: 2
  slug: gunspec-io-categories-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'What changed in the catalogue: records added, updated, removed and merged, with the fields that moved, as a list to read forward from and as RSS'
  name: gunspec-io Changes API
  phrasing_intents:
  - id: listChanges
    intent: List changes to the catalogue
    question: What changed in the firearms catalogue recently?
  - id: getChangesRss
    intent: Get catalogue changes as an RSS feed
    question: Can I read catalogue changes in a feed reader?
  phrasing_ops: 2
  slug: gunspec-io-changes-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Publicly shared user collections
  name: gunspec-io Collections API
  phrasing_intents:
  - id: getPublicCollection
    intent: Open a shared firearms collection
    question: How do I open a public firearms collection someone shared with me?
  phrasing_ops: 1
  slug: gunspec-io-collections-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'Mount interfaces, the attachment catalog and what fits what: a firearm''s resolved interfaces, the attachments that fit it (direct, through a named adapter, or curated), the firearms an attachment fits'
  name: gunspec-io Compatibility API
  phrasing_intents:
  - id: getFirearmInterfaces
    intent: List a firearm's mount interfaces
    question: Which rails, threads and optic cuts does this rifle have?
  - id: getFirearmAttachments
    intent: List attachments that fit a firearm
    question: What suppressors and optics fit my rifle?
  - id: listAttachments
    intent: Browse the attachment catalog
    question: Which handguards and grips are in the catalog?
  - id: getAttachment
    intent: Get one attachment's requirements and effects
    question: What does a given suppressor require and how does it affect the gun?
  - id: getAttachmentFirearms
    intent: List firearms an attachment fits
    question: Which rifles will this optic fit?
  - id: listInterfaceStandards
    intent: List mount interface standards
    question: What rail and muzzle thread standards are in the catalog?
  - id: getInterfaceStandardFirearms
    intent: List firearms exposing an interface standard
    question: Which rifles have a 1/2x28 muzzle thread?
  - id: listPlatforms
    intent: List firearm platforms
    question: What platforms share the same mount interfaces by construction?
  phrasing_ops: 9
  slug: gunspec-io-compatibility-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Armed conflicts referenced by firearm service history
  name: gunspec-io Conflicts API
  phrasing_intents:
  - id: listConflicts
    intent: List armed conflicts with their firearms
    question: Which armed conflicts have firearms recorded in their service histories?
  phrasing_ops: 1
  slug: gunspec-io-conflicts-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  conformant_ops: 7
  description: Changelog entries and blog posts
  name: gunspec-io Content API
  phrasing_intents:
  - id: listChangelog
    intent: List product changelog entries
    question: What new features and fixes were published in the latest product changelog?
  - id: getChangelogEntry
    intent: Get a product changelog entry
    question: What does a specific changelog entry say about a product update?
  - id: listSiteUpdates
    intent: List editorial site updates
    question: What is the editorial team posting about the platform, catalogue or company?
  - id: getSiteUpdate
    intent: Get an editorial site update
    question: What does a specific editorial site update say?
  - id: listSiteNotices
    intent: List active site notices
    question: What banners is the website showing right now?
  - id: getSdkVerification
    intent: Check how SDK examples ran
    question: Did the SDK examples pass their scheduled verification runs?
  - id: getExampleVerification
    intent: Check example verification runs
    question: How did each example on the reference documentation perform in its latest run?
  - id: getContractBadge
    intent: Get the contract status badge
    question: Is the API contract passing, and how many checks failed?
  phrasing_ops: 18
  slug: gunspec-io-content-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Countries of origin and national arsenals
  name: gunspec-io Countries API
  phrasing_intents:
  - id: listCountries
    intent: List countries that operate firearms
    question: Which countries have adopted firearms in the GunSpec catalog?
  - id: getCountryArsenal
    intent: List a country's firearms by operator type
    question: What firearms are in service with a given country?
  phrasing_ops: 2
  slug: gunspec-io-countries-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  conformant_ops: 5
  description: Field coverage and confidence metrics for the dataset
  name: gunspec-io Data Quality API
  phrasing_intents:
  - id: getDataCoverage
    intent: Get per-field completeness across the catalog
    question: How complete are the values for each field across the whole catalog?
  - id: getDataGaps
    intent: Report catalog gaps and integrity checks
    question: Which records are missing values for certain fields?
  - id: listDataTasks
    intent: List data remediation tasks
    question: What data remediation tasks are open or closed?
  - id: summarizeDataTasks
    intent: Count tasks per finding
    question: How many remediation tasks has each finding generated?
  - id: listDataVerifications
    intent: List accepted manufacturer verifications
    question: Which firearm figures have been accepted as confirmed by the manufacturer?
  - id: listDataSources
    intent: List cited sources
    question: Which websites does the catalogue cite, ranked by strength?
  - id: getDataSourcesSummary
    intent: Summarize cited sources
    question: How many sources and citations does the catalogue hold by kind?
  - id: getDataSource
    intent: Get one cited source
    question: What is the standing of one cited source?
  phrasing_ops: 14
  slug: gunspec-io-data-quality-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'Derived views over firearms: family tree, similar models, adoption map, dimensions, game profile, and the cost of marching with them'
  name: gunspec-io Firearm Analysis API
  phrasing_intents:
  - id: getFirearmGameProfile
    intent: Get a firearm's game archetype profile
    question: How do I see the game archetype a firearm is classified as and its strengths and weaknesses?
  - id: getFirearmDimensions
    intent: Get a firearm's metric and imperial dimensions
    question: What are the length and weight of a firearm in both metric and imperial units?
  - id: getFirearmFamilyTree
    intent: Walk a firearm's variant family tree
    question: Which rifles are ancestors or variants of a given firearm?
  - id: getSimilarFirearms
    intent: Find firearms similar to one
    question: Which rifles are most similar to a given firearm?
  - id: getFirearmAdoptionMap
    intent: Get a firearm's adoption map
    question: Which countries adopted a particular firearm and when?
  - id: compareLoadCarriage
    intent: Compare the metabolic cost of carrying firearms
    question: How much energy does a soldier burn carrying each of several rifles?
  - id: compareRecoil
    intent: Compare the free recoil of firearms
    question: How much does each rifle push back when fired?
  - id: comparePointBlank
    intent: Compare point-blank and supersonic range
    question: What is the maximum point-blank range of each rifle?
  phrasing_ops: 9
  slug: gunspec-io-firearm-analysis-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'Cross-catalog queries: random picks, top lists, head-to-head, and filters by feature, action, material, designer, or conflict'
  name: gunspec-io Firearm Discovery API
  phrasing_intents:
  - id: getRandomFirearm
    intent: Draw a random firearm
    question: Can I get a random firearm from the catalog?
  - id: getTopFirearms
    intent: Rank firearms by a measurable stat
    question: Which firearm has the longest barrel in GunSpec?
  - id: getHeadToHead
    intent: Compare two firearms head to head
    question: Who wins in a head to head between two firearms?
  - id: getGameMeta
    intent: List firearms by carrying-game archetype
    question: Which firearms are best for carrying-game archetypes?
  - id: listFirearmActionTypes
    intent: List action types in the catalog
    question: What action types are used across the firearm catalog?
  - id: getFirearmFilterOptions
    intent: Get filter values for the firearm catalog
    question: What categories, manufacturers and calibers can I filter firearms by?
  - id: listFeatureIcons
    intent: List feature icons for the catalog
    question: What feature icons are used across the catalog?
  - id: getFirearmsByFeature
    intent: Find firearms carrying a feature
    question: Which firearms have a threaded barrel?
  phrasing_ops: 15
  slug: gunspec-io-firearm-discovery-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Firearms specifications, search, comparison, and related data
  name: gunspec-io Firearms API
  phrasing_intents:
  - id: listFirearms
    intent: Browse firearms in the database
    question: Can I browse every firearm in the GunSpec database?
  - id: searchFirearms
    intent: Search firearms by text
    question: How do I find a firearm by name, like 'AK-47'?
  - id: resolveFirearm
    intent: Resolve a firearm name to an ID
    question: Which catalog ID does the name 'G19 gen 5 MOS' resolve to?
  - id: resolveFirearms
    intent: Resolve many firearm names at once
    question: How do I resolve dozens of firearm names in one request?
  - id: compareFirearms
    intent: Compare up to five firearms side by side
    question: How do I compare the specs of five rifles side by side?
  - id: getFirearm
    intent: Get a firearm's full specification
    question: What are the full specifications of a particular firearm?
  - id: getFirearmVariants
    intent: List a firearm's direct variants
    question: What are the direct variants of a firearm, like the different models of a pistol?
  - id: getFirearmImages
    intent: List the images of a firearm
    question: Which images are available for a firearm?
  phrasing_ops: 16
  slug: gunspec-io-firearms-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'Game-balance analysis: balance report, tier list, matchups, role roster, and stat distribution'
  name: gunspec-io Game API
  phrasing_intents:
  - id: getGameBalanceReport
    intent: Find over- and under-tuned weapons
    question: Are any firearms under- or over-tuned compared to the rest of the catalog?
  - id: getGameTierList
    intent: Tier firearms by a game stat
    question: What are the S-tier firearms for a given stat?
  - id: getGameMatchups
    intent: Compare two firearms in the game
    question: Which firearm wins in a head-to-head comparison?
  - id: getGameRoleRoster
    intent: Get firearms best for a gameplay role
    question: Which firearms are best for a particular role?
  - id: getGameStatDistribution
    intent: Profile one game stat across the catalog
    question: What is the mean and standard deviation of a stat across all firearms?
  phrasing_ops: 5
  slug: gunspec-io-game-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Versioned game stats snapshots. Pin your game to a specific dataset version (e.g., "2025.1") so rebalancing changes don't break your build mid-development. List available versions, then query firearms
  name: gunspec-io Game Stats API
  phrasing_intents:
  - id: getFirearmGameStats
    intent: Get live game balance stats for a firearm
    question: How is a firearm's game balance currently scored on a 0-100 scale?
  - id: listGameStatsVersions
    intent: List game stats snapshot versions
    question: What snapshot versions of game stats are available?
  - id: listGameStatsSnapshotFirearms
    intent: List firearms in a snapshot version
    question: Which firearms were in a particular game stats snapshot?
  - id: getGameStatsSnapshotFirearm
    intent: Get one firearm's stats from a snapshot
    question: What was a firearm's game balance in a past snapshot?
  phrasing_ops: 4
  slug: gunspec-io-game-stats-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Health and readiness checks
  name: gunspec-io Health API
  phrasing_intents:
  - id: getHealth
    intent: Check that the API worker is running
    question: Is the GunSpec API worker up and running?
  - id: getReady
    intent: Check that the API can serve data
    question: Is the database reachable so the API can serve requests?
  phrasing_ops: 2
  slug: gunspec-io-health-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: Firearm manufacturers, their products, timelines, and statistics
  name: gunspec-io Manufacturers API
  phrasing_intents:
  - id: listManufacturers
    intent: List firearm manufacturers
    question: Which firearm manufacturers are in the database?
  - id: getManufacturer
    intent: Get a firearm manufacturer
    question: When was a particular manufacturer founded and where is its website?
  - id: getManufacturerFirearms
    intent: List a manufacturer's firearms
    question: What firearms does a manufacturer produce?
  - id: getManufacturerTimeline
    intent: Plot a manufacturer's product timeline
    question: When did a manufacturer introduce each of its firearms?
  - id: getManufacturerStats
    intent: Get a manufacturer's statistics
    question: How many firearms does a manufacturer make, and in how many calibers?
  phrasing_ops: 5
  slug: gunspec-io-manufacturers-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'Research papers: technical reports on the catalogue, each with its authors, review status and the requests that reproduce its figures'
  name: gunspec-io Papers API
  phrasing_intents:
  - id: listResearchPapers
    intent: List published research papers
    question: Which technical reports and published methods has GunSpec published?
  - id: getResearchPaper
    intent: Get a research paper
    question: How do I read the full body and authors of one research paper?
  phrasing_ops: 2
  slug: gunspec-io-papers-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: New firearm models, each with the dates it was announced and first read, its alternate names and the sources that name it
  name: gunspec-io Releases API
  phrasing_intents:
  - id: listReleases
    intent: List new firearm models announced recently
    question: Which new firearm models were announced this week?
  phrasing_ops: 1
  slug: gunspec-io-releases-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'The seller layer: who stocks a catalogued part or firearm, and where to buy it. Public reads on any record, and a private surface for an Enterprise shop to keep its own listings from a server. GunSpec'
  name: gunspec-io Seller API
  phrasing_intents:
  - id: getAttachmentOffers
    intent: Find where to buy an attachment
    question: Which vendors sell a specific firearm attachment?
  - id: getFirearmOffers
    intent: Find where to buy a firearm
    question: Who sells a particular firearm and at what price?
  - id: followOffer
    intent: Click through to a seller listing
    question: How do I send a visit to a seller's product page from a listing?
  - id: listVendorShops
    intent: List the shops a key runs
    question: Which shops is my API key named on?
  - id: listVendorOffers
    intent: Read a shop's listings
    question: What does my shop currently hold in stock?
  - id: pushVendorOffers
    intent: Upsert vendor offers
    question: How do I push a batch of firearm and part offers?
  - id: updateVendorOffer
    intent: Update one listing
    question: How do I change just the price of one listing?
  - id: deleteVendorOffer
    intent: Withdraw a listing
    question: How do I remove one offer from a shop?
  phrasing_ops: 8
  slug: gunspec-io-seller-api
- baseURL: https://api.gunspec.io
  baseurl_source: declared
  description: 'Aggregate database statistics: coverage, distribution by category, era, country, material, and action type'
  name: gunspec-io Statistics API
  phrasing_intents:
  - id: getStatsSummary
    intent: Get headline counts for the catalog
    question: How many firearms, manufacturers and calibers are in the catalog?
  - id: getProductionStatusStats
    intent: Count firearms by production status
    question: How many firearms are still in production versus discontinued?
  - id: getFieldCoverageStats
    intent: Get field coverage percentages
    question: What share of records carry each major specification field?
  - id: getCatalogCoverageStats
    intent: Get catalog coverage by grouping
    question: How is the catalog distributed across manufacturers, categories and countries?
  - id: getPopularCalibers
    intent: Rank calibers by adoption
    question: Which cartridges are chambered by the most firearms?
  - id: getProlificManufacturers
    intent: Rank manufacturers by output
    question: Which manufacturers have the most firearms in the catalog?
  - id: getStatsByCategory
    intent: Count firearms by category
    question: How many firearms are in each category, and what is the average weight and barrel length?
  - id: getStatsByEra
    intent: Count firearms by decade of introduction
    question: How many firearms were introduced in each decade?
  phrasing_ops: 14
  slug: gunspec-io-statistics-api
artifact_total: 68
common:
- group: other
  href: https://artifacts.apis.io/gunspec-io/capabilities/gunspec-io-capability-edges.yml
  title: gunspec-io Business Capability Map
  type: CapabilityMap
  url: capabilities/gunspec-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gunspec-io/agentic-access/gunspec-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gunspec-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gunspec-io/rate-limits/gunspec-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gunspec-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gunspec-io/plans/gunspec-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gunspec-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gunspec-io/rules/gunspec-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gunspec-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gunspec-io/json-ld/gunspec-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gunspec-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gunspec-io/vocabulary/gunspec-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gunspec-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gunspec-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gunspec-io/data-model/gunspec-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gunspec-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gunspec-io/changelog/gunspec-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gunspec-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://gunspec.io/en/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/gunspec-io/authentication/gunspec-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gunspec-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/gunspec-io/lifecycle/gunspec-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gunspec-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gunspec-io/errors/gunspec-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gunspec-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gunspec-io/conformance/gunspec-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gunspec-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gunspec-io/llms/gunspec-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gunspec-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/gunspec-io/well-known/gunspec-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gunspec-io-security.txt
- group: agent
  href: https://artifacts.apis.io/gunspec-io/well-known/gunspec-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gunspec-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gunspec-io/hosts/gunspec-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gunspec-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/gunspec-io/vendors/gunspec-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gunspec-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gunspec-io/packages/gunspec-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gunspec-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gunspec-io/packages/gunspec-io-packages.yml
  title: ''
  type: Packages
  url: packages/gunspec-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gunspec.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gunspec.io/en/privacy
- group: start
  title: ''
  type: Login
  url: https://app.gunspec.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gunspec
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gunspec.io/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.gunspec.io/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gunspec.io/en/sdk/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gunspec.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/gunspec-io/security/gunspec-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gunspec-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gunspec-io/security/gunspec-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gunspec-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gunspec.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gunspec.io
- group: commercial
  title: ''
  type: Pricing
  url: https://gunspec.io/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/QbN5GhwtgU
- group: commercial
  href: https://artifacts.apis.io/gunspec-io/terms/gunspec-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gunspec-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gunspec-io/privacy/gunspec-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gunspec-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gunspec-io/eligibility/gunspec-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gunspec-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gunspec-io/ai-preferences/gunspec-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gunspec-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gunspec-io/data-license/gunspec-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gunspec-io-data-license.yml
created: '2026-10-30'
description: 'A firearm database API for developers: specifications for over 8,500 guns, every figure sourced. The REST API offers endpoints for firearms, ammunition, manufacturers, and accessories, plus SDKs for popular languages and an MCP server. A free plan is available, with paid tiers for higher rate limits.'
finops:
- has_sources: true
  method: derived
  name: gunspec-io Finops
  primary_unit: ''
  service_category: ''
  slug: gunspec-io-finops
  template: true
image: https://gunspec.io/logo/logo.svg
json_schemas:
- name: AdoptionMap
  property_count: 3
  slug: gunspec-io-adoption-map
- name: AmmunitionLoad
  property_count: 25
  slug: gunspec-io-ammunition-load
- name: ApiContractRun
  property_count: 14
  slug: gunspec-io-api-contract-run
- name: AttachmentDetail
  property_count: 30
  slug: gunspec-io-attachment-detail
- name: AttachmentFit
  property_count: 31
  slug: gunspec-io-attachment-fit
- name: Caliber
  property_count: 39
  slug: gunspec-io-caliber
- name: CategoryFirearmListItem
  property_count: 10
  slug: gunspec-io-category-firearm-list-item
- name: Category
  property_count: 3
  slug: gunspec-io-category
- name: DataReport
  property_count: 10
  slug: gunspec-io-data-report
- name: FamilyTree
  property_count: 3
  slug: gunspec-io-family-tree
- name: FavoriteFirearm
  property_count: 18
  slug: gunspec-io-favorite-firearm
- name: FirearmDimensions
  property_count: 4
  slug: gunspec-io-firearm-dimensions
- name: FirearmGameStats
  property_count: 10
  slug: gunspec-io-firearm-game-stats
- name: FirearmListItem
  property_count: 17
  slug: gunspec-io-firearm-list-item
- name: FirearmSearchResult
  property_count: 20
  slug: gunspec-io-firearm-search-result
- name: GameProfile
  property_count: 13
  slug: gunspec-io-game-profile
- name: GameStatsSnapshotEntry
  property_count: 10
  slug: gunspec-io-game-stats-snapshot-entry
- name: GameStatsVersion
  property_count: 5
  slug: gunspec-io-game-stats-version
- name: HeadToHeadFirearm
  property_count: 16
  slug: gunspec-io-head-to-head-firearm
- name: InlineMediaItem
  property_count: 6
  slug: gunspec-io-inline-media-item
- name: ManufacturerFirearmListItem
  property_count: 10
  slug: gunspec-io-manufacturer-firearm-list-item
- name: Manufacturer
  property_count: 16
  slug: gunspec-io-manufacturer
- name: OfferStatus
  property_count: 0
  slug: gunspec-io-offer-status
- name: OfferTargetKind
  property_count: 0
  slug: gunspec-io-offer-target-kind
- name: Pagination
  property_count: 5
  slug: gunspec-io-pagination
- name: PopularFirearm
  property_count: 10
  slug: gunspec-io-popular-firearm
- name: PublicOffer
  property_count: 9
  slug: gunspec-io-public-offer
- name: ResolvedInterface
  property_count: 8
  slug: gunspec-io-resolved-interface
- name: SdkVerificationRun
  property_count: 12
  slug: gunspec-io-sdk-verification-run
- name: SimilarFirearm
  property_count: 11
  slug: gunspec-io-similar-firearm
- name: SupportTicket
  property_count: 10
  slug: gunspec-io-support-ticket
- name: TimelineEntry
  property_count: 8
  slug: gunspec-io-timeline-entry
- name: TopFirearm
  property_count: 6
  slug: gunspec-io-top-firearm
- name: WebhookEndpointCreated
  property_count: 8
  slug: gunspec-io-webhook-endpoint-created
- name: WebhookEndpoint
  property_count: 7
  slug: gunspec-io-webhook-endpoint
jsonld:
- class_count: 88
  name: Gunspec Io Context
  property_count: 316
  slug: gunspec-io-context
layout: provider
modified: '2026-10-30'
name: gunspec-io
nav: Providers
network: true
overview: 'gunspec-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Ammunition API, Calibers API, and 19 more. Tagged areas include Firearms, Database, Specification, SDK, and MCP.


  The gunspec-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gunspec-io''s developer surface includes changelog, authentication, engineering blog, getting-started guide, API reference, documentation, pricing, and 34 more developer resources.'
plans:
- name: gunspec-io Plans Pricing
  plan_count: 4
  slug: gunspec-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 12
  name: gunspec-io Rate Limits
  slug: gunspec-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: gunspec-io API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 6
  slug: gunspec-io-rules
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.12
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 59.8
    discoverability: 83.9
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/gunspec-io/gunspec-io-2026-11-03T133124.png
security:
- kind: authentication
  name: gunspec-io Authentication
  slug: gunspec-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: gunspec-io Domain Security
  slug: gunspec-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: gunspec-io Vulnerability Disclosure
  slug: gunspec-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: list-firearms
  slug: gunspec-io-list-firearms
  url: https://artifacts.apis.io/gunspec-io/skills/gunspec-io-list-firearms.md
- name: search-firearms
  slug: gunspec-io-search-firearms
  url: https://artifacts.apis.io/gunspec-io/skills/gunspec-io-search-firearms.md
slug: gunspec-io
tags:
- Firearms
- Database
- Specification
- SDK
- MCP
website: https://gunspec.io/
---
