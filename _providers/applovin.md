---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: AppLovin Agentic Access
  operation_count: 30
  slug: applovin-agentic-access
  summary_line: 30 operations · 14 acting
api_count: 11
apis:
- baseURL: https://o.applovin.com/mediation/v1
  baseurl_source: declared
  description: Ad unit lifecycle and configuration
  name: AppLovin Ad Units API
  phrasing_intents:
  - id: listAdUnits
    intent: List ad units
    question: Which ad units are set up for my app?
  - id: createAdUnit
    intent: Create an ad unit
    question: How do I add a new banner ad unit to an app?
  - id: getAdUnit
    intent: Get an ad unit
    question: What ad network settings and bid floors does one ad unit have?
  - id: updateAdUnit
    intent: Update an ad unit
    question: How do I change the bid floors on an existing ad unit?
  phrasing_ops: 4
  slug: applovin-ad-units-api
- baseURL: https://r.applovin.com
  baseurl_source: declared
  description: Creative-level performance reporting
  name: AppLovin Asset Reporting API
  phrasing_intents:
  - id: getAssetReport
    intent: Get asset-level performance for a symbolic range
    question: How do I get impressions, clicks and CTR for my AppDiscovery creatives over the last 7 days?
  - id: getAssetAnalyticsReport
    intent: Get asset-level performance for a custom date range
    question: How do I get creative performance for a custom date range within the 45-day window?
  phrasing_ops: 2
  slug: applovin-asset-reporting-api
- baseURL: https://api.ads.axon.ai/manage/v1
  baseurl_source: declared
  description: Creative asset upload and listing
  name: AppLovin Assets API
  phrasing_intents:
  - id: listAssets
    intent: List creative assets
    question: Which creative assets are in my account?
  - id: uploadAssets
    intent: Upload creative assets
    question: How do I upload creative files for Axon campaigns?
  - id: getAssetUploadResult
    intent: Check an asset upload
    question: Has my asset upload finished?
  phrasing_ops: 3
  slug: applovin-assets-api
- baseURL: https://api.ads.axon.ai/manage/v1
  baseurl_source: declared
  description: Campaign create / update / list operations
  name: AppLovin Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List AppDiscovery campaigns
    question: Which AppDiscovery campaigns are running on my account?
  - id: createCampaign
    intent: Create an AppDiscovery campaign
    question: How do I launch a new AppDiscovery campaign?
  - id: updateCampaign
    intent: Update an AppDiscovery campaign
    question: Can I pause or resume an existing AppDiscovery campaign?
  phrasing_ops: 3
  slug: applovin-campaigns-api
- baseURL: https://b.applovin.com
  baseurl_source: declared
  description: Server-to-server conversion event ingestion
  name: AppLovin Conversion Events API
  phrasing_intents:
  - id: postConversionEvents
    intent: Send server-side conversion events
    question: How do I send a page view or lead conversion from my server to Axon?
  phrasing_ops: 1
  slug: applovin-conversion-events-api
- baseURL: https://api.ads.axon.ai/manage/v1
  baseurl_source: declared
  description: Creative set lifecycle operations
  name: AppLovin Creative Sets API
  phrasing_intents:
  - id: listCreativeSets
    intent: List creative sets
    question: Which creative sets exist in my account?
  - id: listCreativeSetsByCampaignId
    intent: List creative sets grouped by campaign
    question: What creative sets belong to a given campaign?
  - id: createCreativeSet
    intent: Create a creative set
    question: How do I create a new creative set for a campaign?
  - id: updateCreativeSet
    intent: Update a creative set
    question: Can I change the assets or status of an existing creative set?
  - id: cloneCreativeSet
    intent: Clone a creative set into a campaign
    question: Can I duplicate an existing creative set into the same campaign?
  phrasing_ops: 5
  slug: applovin-creative-sets-api
- baseURL: https://o.applovin.com/mediation/v1
  baseurl_source: declared
  description: Ad unit A/B experiment management
  name: AppLovin Experiments API
  phrasing_intents:
  - id: getAdUnitExperiment
    intent: Get an ad unit experiment
    question: What is the current experiment configuration for an ad unit?
  - id: upsertAdUnitExperiment
    intent: Create, update or promote an ad unit experiment
    question: How do I create an ad unit experiment?
  - id: getAdUnitExperimentWaterfall
    intent: Get an ad unit experiment segment
    question: What ad networks and bid floors are in a segment of an ad unit experiment?
  - id: updateAdUnitExperimentWaterfall
    intent: Update an ad unit experiment segment
    question: How do I change the bid floors in an ad unit experiment segment?
  phrasing_ops: 4
  slug: applovin-experiments-api
- baseURL: https://r.applovin.com
  baseurl_source: declared
  description: Campaign performance reporting for advertisers and publishers
  name: AppLovin Growth Reporting API
  phrasing_intents:
  - id: getGrowthReport
    intent: Get Axon campaign performance reports
    question: How do I pull Axon campaign performance for a date range?
  phrasing_ops: 1
  slug: applovin-growth-reporting-api
- baseURL: https://r.applovin.com
  baseurl_source: declared
  description: Mediation revenue and user-level reporting
  name: AppLovin Revenue Reporting API
  phrasing_intents:
  - id: getMaxRevenueReport
    intent: Get MAX revenue and user-level metrics
    question: How much revenue did my MAX mediation account earn last month?
  phrasing_ops: 1
  slug: applovin-revenue-reporting-api
- baseURL: https://o.applovin.com/mediation/v1
  baseurl_source: declared
  description: Test device management
  name: AppLovin Test Devices API
  phrasing_intents:
  - id: listTestDevices
    intent: List test devices
    question: Which devices are on my test device list?
  - id: createTestDevice
    intent: Add a test device
    question: How do I add a test device for ad testing?
  - id: getTestDevice
    intent: Get a test device
    question: How do I look up one test device?
  - id: updateTestDevice
    intent: Update a test device
    question: Can I change the name or network of an existing test device?
  phrasing_ops: 4
  slug: applovin-test-devices-api
- baseURL: https://o.applovin.com/mediation/v1
  baseurl_source: declared
  description: Per-segment waterfall management
  name: AppLovin Waterfalls API
  phrasing_intents:
  - id: getAdUnitWaterfall
    intent: Get an ad unit's waterfall for a segment
    question: What bid floors and ad networks are in a segment of my ad unit?
  - id: updateAdUnitWaterfall
    intent: Edit an ad unit's waterfall for a segment
    question: How do I change the bid floors or ad networks in a segment?
  phrasing_ops: 2
  slug: applovin-waterfalls-api
artifact_total: 62
asyncapis:
- description: ''
  name: Applovin Webhooks
  slug: applovin-webhooks
collections:
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units API
  slug: postman-applovin-ad-units-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Asset Reporting API
  slug: postman-applovin-asset-reporting-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Assets API
  slug: postman-applovin-assets-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Campaigns API
  slug: postman-applovin-campaigns-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Conversion Events API
  slug: postman-applovin-conversion-events-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Creative Sets API
  slug: postman-applovin-creative-sets-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Experiments API
  slug: postman-applovin-experiments-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Growth Reporting API
  slug: postman-applovin-growth-reporting-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Revenue Reporting API
  slug: postman-applovin-revenue-reporting-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Test Devices API
  slug: postman-applovin-test-devices-api
- collection_type: postman
  name: AppLovin Axon Campaign Management Ad Units Waterfalls API
  slug: postman-applovin-waterfalls-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units API
  slug: open-applovin-ad-units-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Asset Reporting API
  slug: open-applovin-asset-reporting-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Assets API
  slug: open-applovin-assets-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Campaigns API
  slug: open-applovin-campaigns-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Conversion Events API
  slug: open-applovin-conversion-events-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Creative Sets API
  slug: open-applovin-creative-sets-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Experiments API
  slug: open-applovin-experiments-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Growth Reporting API
  slug: open-applovin-growth-reporting-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Revenue Reporting API
  slug: open-applovin-revenue-reporting-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Test Devices API
  slug: open-applovin-test-devices-api
- collection_type: open
  name: AppLovin Axon Campaign Management Ad Units Waterfalls API
  slug: open-applovin-waterfalls-api
common:
- group: other
  href: https://artifacts.apis.io/applovin/capabilities/applovin-capability-edges.yml
  title: AppLovin Business Capability Map
  type: CapabilityMap
  url: capabilities/applovin-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/applovin/overview
- group: agent
  href: https://artifacts.apis.io/applovin/agentic-access/applovin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/applovin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/applovin/security/applovin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applovin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/applovin/authentication/applovin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/applovin-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/applovin
- group: company
  title: ''
  type: Website
  url: https://www.applovin.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.applovin.com
- group: start
  title: Developer portal (developers.applovin.com redirects here)
  type: DeveloperPortal
  url: https://support.applovin.com
- group: operate
  title: ''
  type: Support
  url: https://support.applovin.com
- group: company
  title: ''
  type: Blog
  url: https://www.applovin.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.applovin.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.applovin.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AppLovin
- group: build
  title: MAX Android SDK
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-SDK-Android
- group: build
  title: MAX iOS SDK
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-SDK-iOS
- group: build
  title: MAX Swift Package
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Swift-Package
- group: build
  title: MAX Unity Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Unity-Plugin
- group: build
  title: MAX React Native Plugin
  type: SDKs
  url: https://www.npmjs.com/package/react-native-applovin-max
- group: build
  title: MAX Flutter Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Flutter
- group: build
  title: MAX Cordova Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Cordova
- group: build
  title: MAX Unreal Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Unreal
- group: build
  title: MAX Defold Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Defold
- group: build
  title: MAX Godot Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Godot
- group: build
  title: MAX Adobe AIR Plugin
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-AIR
- group: build
  title: MAX Ad Review Android SDK
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Ad-Review-SDK-Android
- group: build
  title: MAX Ad Review iOS SDK
  type: SDKs
  url: https://github.com/AppLovin/AppLovin-MAX-Ad-Review-SDK-iOS
- group: build
  title: MAX Unity Demo App
  type: CodeExamples
  url: https://github.com/AppLovin/AppLovin-MAX-Unity-Plugin
- group: build
  title: AppLovin CocoaPods Specs Repository
  type: Tools
  url: https://github.com/AppLovin/CocoaPods-Specs
- group: build
  title: Homebrew Mobile Tools Tap
  type: Tools
  url: https://github.com/AppLovin/homebrew-Mobile-Tools
- group: design
  href: https://artifacts.apis.io/applovin/rules/applovin-rules.yml
  title: AppLovin Spectral Ruleset
  type: SpectralRules
  url: rules/applovin-rules.yml
- group: design
  href: https://artifacts.apis.io/applovin/json-ld/applovin-context.jsonld
  title: AppLovin JSON-LD Context
  type: JSONLD
  url: json-ld/applovin-context.jsonld
- group: design
  href: https://artifacts.apis.io/applovin/vocabulary/applovin-vocabulary.yml
  title: AppLovin Domain Vocabulary
  type: Vocabulary
  url: vocabulary/applovin-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/applovin/json-schema/applovin-campaign-schema.json
  title: AppLovin Campaign Schema
  type: JSONSchema
  url: json-schema/applovin-campaign-schema.json
- group: docs
  href: https://artifacts.apis.io/applovin/json-schema/applovin-creative-set-schema.json
  title: AppLovin Creative Set Schema
  type: JSONSchema
  url: json-schema/applovin-creative-set-schema.json
- group: docs
  href: https://artifacts.apis.io/applovin/json-schema/applovin-ad-unit-schema.json
  title: AppLovin Ad Unit Schema
  type: JSONSchema
  url: json-schema/applovin-ad-unit-schema.json
- group: docs
  href: https://artifacts.apis.io/applovin/json-schema/applovin-conversion-event-schema.json
  title: AppLovin Conversion Event Schema
  type: JSONSchema
  url: json-schema/applovin-conversion-event-schema.json
- group: build
  href: https://artifacts.apis.io/applovin/packages/applovin-packages.yml
  title: AppLovin SDK + package inventory
  type: Packages
  url: packages/applovin-packages.yml
- group: build
  href: https://artifacts.apis.io/applovin/packages/applovin-packages.yml
  title: AppLovin first-party SDK inventory
  type: SDKs
  url: packages/applovin-packages.yml
- group: agent
  href: https://artifacts.apis.io/applovin/mcp/applovin-mcp.yml
  title: Candidate MCP tool surface (no server published)
  type: X-MCPServerCandidate
  url: mcp/applovin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/applovin/llms/applovin-llms.txt
  title: AppLovin llms.txt (generated)
  type: LLMsTxt
  url: llms/applovin-llms.txt
- group: design
  href: https://artifacts.apis.io/applovin/conformance/applovin-conformance.yml
  title: AppLovin standards conformance
  type: Conformance
  url: conformance/applovin-conformance.yml
- group: design
  href: https://artifacts.apis.io/applovin/errors/applovin-problem-types.yml
  title: AppLovin error catalog
  type: ErrorCatalog
  url: errors/applovin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/applovin/lifecycle/applovin-lifecycle.yml
  title: AppLovin API lifecycle
  type: Lifecycle
  url: lifecycle/applovin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/applovin/conventions/applovin-conventions.yml
  title: AppLovin API conventions
  type: Conventions
  url: conventions/applovin-conventions.yml
- group: design
  href: https://artifacts.apis.io/applovin/conventions/applovin-conventions.yml
  title: Conversion API dedupe_id deduplication contract
  type: Idempotency
  url: conventions/applovin-conventions.yml
- group: operate
  href: https://artifacts.apis.io/applovin/changelog/applovin-changelog.yml
  title: AppLovin MAX SDK changelog
  type: ChangeLog
  url: changelog/applovin-changelog.yml
- group: start
  href: https://artifacts.apis.io/applovin/sandbox/applovin-sandbox.yml
  title: MAX SDK test mode (no API sandbox)
  type: Sandbox
  url: sandbox/applovin-sandbox.yml
- group: design
  href: https://artifacts.apis.io/applovin/data-model/applovin-data-model.yml
  title: AppLovin entity-relationship model
  type: DataModel
  url: data-model/applovin-data-model.yml
- group: design
  href: https://artifacts.apis.io/applovin/asyncapi/applovin-webhooks.yml
  title: AppLovin server-to-server postback catalog
  type: Webhooks
  url: asyncapi/applovin-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/applovin/skills/_index.yml
  title: AppLovin agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/applovin/rate-limits/applovin-rate-limits.yml
  title: AppLovin published rate limits
  type: RateLimits
  url: rate-limits/applovin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/applovin/plans/applovin-plans-pricing.yml
  title: AppLovin plans (none published)
  type: Plans
  url: plans/applovin-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/applovin/finops/applovin-finops.yml
  title: ''
  type: FinOps
  url: finops/applovin-finops.yml
- group: start
  title: ''
  type: SignUp
  url: https://max.applovin.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://support.applovin.com/en/max/reporting-apis/revenue-reporting-api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.applovin.com/en/growth/getting-started
- group: build
  title: AppLovin Postman workspace (API Evangelist)
  type: Postman
  url: https://www.postman.com/kinlaneapi/applovin/overview
created: '2026-05-04'
description: AppLovin is a marketing platform that helps businesses reach, monetize, and grow their global audiences through mobile advertising, mediation, and analytics. The company operates platforms including AppDiscovery (Axon) for performance-based user acquisition, MAX for in-app bidding mediation, Adjust for mobile measurement, and Wurl for connected TV. AppLovin provides SDKs and REST APIs that allow app developers and advertisers to integrate ad serving, monetization, campaign management, conversion tracking, and reporting capabilities into their applications.
examples:
- key_count: 3
  name: AppLovin Axon Campaign Management Create Example
  slug: applovin-axon-campaign-management-create-example
- key_count: 3
  name: AppLovin Axon Campaign Management List Example
  slug: applovin-axon-campaign-management-list-example
- key_count: 3
  name: AppLovin Conversion Api Lead Gen Example
  slug: applovin-conversion-api-lead-gen-example
- key_count: 3
  name: AppLovin Growth Asset Reporting Example
  slug: applovin-growth-asset-reporting-example
- key_count: 3
  name: AppLovin Growth Reporting Example
  slug: applovin-growth-reporting-example
- key_count: 3
  name: AppLovin Max Ad Unit Management Create Example
  slug: applovin-max-ad-unit-management-create-example
- key_count: 3
  name: AppLovin Max Ad Unit Management List Example
  slug: applovin-max-ad-unit-management-list-example
- key_count: 3
  name: AppLovin Max Revenue Reporting Example
  slug: applovin-max-revenue-reporting-example
finops:
- has_sources: false
  method: generated
  name: AppLovin Finops
  primary_unit: ''
  service_category: API
  slug: applovin-finops
  template: true
image: https://www.applovin.com/favicon.ico
json_schemas:
- name: AppLovin MAX Ad Unit
  property_count: 12
  slug: applovin-ad-unit
- name: AppLovin Axon Campaign
  property_count: 14
  slug: applovin-campaign
- name: AppLovin Conversion Event
  property_count: 6
  slug: applovin-conversion-event
- name: AppLovin Creative Set
  property_count: 9
  slug: applovin-creative-set
json_structures:
- name: AppLovin Ad Unit Structure
  property_count: 0
  slug: applovin-ad-unit-structure
- name: AppLovin Campaign Structure
  property_count: 0
  slug: applovin-campaign-structure
- name: AppLovin Conversion Event Structure
  property_count: 0
  slug: applovin-conversion-event-structure
jsonld:
- class_count: 50
  name: Applovin Context
  property_count: 10
  slug: applovin-context
layout: provider
modified: '2026-08-13'
name: AppLovin
nav: Providers
network: true
overview: 'AppLovin is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Ad Units API, Asset Reporting API, Assets API, and 8 more. Tagged areas include Advertising, Mobile, AdTech, App Monetization, and Mediation.


  The AppLovin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  AppLovin''s developer surface includes authentication, documentation, support, engineering blog, code examples, tooling, changelog, and 51 more developer resources.'
plans:
- name: AppLovin Plans Pricing
  plan_count: 0
  slug: applovin-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: AppLovin Rate Limits
  slug: applovin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AppLovin — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: applovin-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: AppLovin API Rules
  rule_count: 28
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 15
  slug: applovin-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.87
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.0
    catalog_earned_first_party: 8.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 36.5
    developer_ergonomics: 46.5
    discoverability: 78.6
    operational_transparency: 45.2
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/applovin/applovin-2026-06-20T172326.png
security:
- kind: authentication
  name: AppLovin Authentication
  slug: applovin-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: AppLovin Domain Security
  slug: applovin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Configure a MAX ad unit waterfall
  slug: applovin-configure-max-waterfall
  url: https://artifacts.apis.io/applovin/skills/applovin-configure-max-waterfall.md
- name: Launch an AppLovin campaign with creatives
  slug: applovin-launch-campaign-with-creatives
  url: https://artifacts.apis.io/applovin/skills/applovin-launch-campaign-with-creatives.md
- name: Pull AppLovin revenue and performance reports
  slug: applovin-pull-revenue-reports
  url: https://artifacts.apis.io/applovin/skills/applovin-pull-revenue-reports.md
- name: Send web conversion events to AppLovin
  slug: applovin-send-conversion-events
  url: https://artifacts.apis.io/applovin/skills/applovin-send-conversion-events.md
slug: applovin
tags:
- Advertising
- Mobile
- AdTech
- App Monetization
- Mediation
- User Acquisition
- Marketing Technology
- Conversion Tracking
website: https://www.applovin.com
---
