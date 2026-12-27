---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: stream-estate Agentic Access
  operation_count: 13
  slug: stream-estate-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.stream.estate
  baseurl_source: declared
  conformant_ops: 0
  description: Market indicators, points of interest and location lookups.
  name: stream-estate Indicators API
  phrasing_intents:
  - id: getPricePerMeter
    intent: Get price per square meter evolution
    question: How has the price per square meter changed in Paris over the last year?
  - id: getPointsOfInterest
    intent: Find points of interest near a location
    question: What schools and parks are within a 500-meter radius of a property?
  - id: locationAutocomplete
    intent: Autocomplete a city or department name
    question: How do I find the IRI for a city to use in filters?
  - id: getCities
    intent: List cities matching a name or zipcode
    question: Which cities match a given name or zipcode?
  phrasing_ops: 4
  slug: stream-estate-indicators-api
- baseURL: https://api.stream.estate
  baseurl_source: declared
  description: Query aggregated real estate properties and their adverts.
  name: stream-estate Properties API
  phrasing_intents:
  - id: getProperties
    intent: List properties matching criteria
    question: Which properties cost under a given budget and have a surface above a minimum?
  - id: getProperty
    intent: Get one property
    question: What are the details of a specific property?
  - id: getSimilarProperties
    intent: List properties similar to one
    question: Which properties are similar to a given property?
  phrasing_ops: 3
  slug: stream-estate-properties-api
- baseURL: https://api.stream.estate
  baseurl_source: declared
  description: Saved searches with webhook or email notifications.
  name: stream-estate Searches API
  phrasing_intents:
  - id: getSearches
    intent: List saved property searches
    question: Which saved property searches do I have?
  - id: createSearch
    intent: Save a new property search
    question: How do I save a new search for properties in a city?
  - id: getSearch
    intent: Get one saved search
    question: What are the criteria of a specific saved search?
  - id: updateSearch
    intent: Update a saved search
    question: How do I change the budget range on an existing search?
  - id: deleteSearch
    intent: Delete a saved search
    question: How do I remove a saved search?
  phrasing_ops: 5
  slug: stream-estate-searches-api
- baseURL: https://api.stream.estate
  baseurl_source: declared
  description: Tools to test webhook integrations.
  name: stream-estate Webhooks API
  phrasing_intents:
  - id: simulateWebhook
    intent: Send a test webhook to my endpoint
    question: How do I test that my server receives a match webhook?
  phrasing_ops: 1
  slug: stream-estate-webhooks-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/stream-estate/capabilities/stream-estate-capability-edges.yml
  title: stream-estate Business Capability Map
  type: CapabilityMap
  url: capabilities/stream-estate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stream-estate/agentic-access/stream-estate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stream-estate-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stream-estate/rules/stream-estate-rules.yml
  title: ''
  type: Spectral
  url: rules/stream-estate-rules.yml
- group: design
  href: https://artifacts.apis.io/stream-estate/json-ld/stream-estate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stream-estate-context.jsonld
- group: design
  href: https://artifacts.apis.io/stream-estate/vocabulary/stream-estate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stream-estate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stream-estate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stream-estate/data-model/stream-estate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stream-estate-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stream-estate/changelog/stream-estate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stream-estate-changelog.yml
- group: design
  href: https://artifacts.apis.io/stream-estate/conventions/stream-estate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stream-estate-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stream-estate/authentication/stream-estate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stream-estate-authentication.yml
- group: design
  href: https://artifacts.apis.io/stream-estate/errors/stream-estate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stream-estate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stream-estate/conformance/stream-estate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stream-estate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stream-estate/llms/stream-estate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stream-estate-llms.txt
- group: other
  href: https://artifacts.apis.io/stream-estate/a2a/stream-estate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stream-estate-a2a.yml
- group: agent
  href: https://artifacts.apis.io/stream-estate/mcp/stream-estate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stream-estate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stream-estate/well-known/stream-estate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stream-estate-well-known.yml
- group: other
  href: https://artifacts.apis.io/stream-estate/hosts/stream-estate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stream-estate-hosts.yml
- group: other
  href: https://artifacts.apis.io/stream-estate/vendors/stream-estate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stream-estate-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://stream.estate/legal/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.stream.estate/changelog
- group: start
  title: ''
  type: SignUp
  url: https://stream.estate/signup
- group: auth
  href: https://artifacts.apis.io/stream-estate/security/stream-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stream-estate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stream.estate/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stream.estate
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stream.estate
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stream.estate/introduction
- group: operate
  title: ''
  type: Support
  url: https://stream.estate/contact
- group: company
  title: ''
  type: Blog
  url: https://stream.estate/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StreamEstate
- group: commercial
  title: ''
  type: Pricing
  url: https://stream.estate/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stream.estate/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stream.estate/privacy
- group: commercial
  href: https://artifacts.apis.io/stream-estate/terms/stream-estate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stream-estate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stream-estate/privacy/stream-estate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stream-estate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stream-estate/eligibility/stream-estate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stream-estate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stream-estate/ai-preferences/stream-estate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stream-estate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stream-estate/data-license/stream-estate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stream-estate-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://stream.estate/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.stream.estate/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.stream.estate/.well-known/skills/index.json
created: '2026-10-31'
description: Stream.Estate provides a real-time real estate data API for PropTech companies, delivering over 50 million deduplicated property listings sourced from more than 1,500 data providers across France. The platform offers comprehensive market analytics, property insights, and live updates, enabling developers to build valuation tools, lead generation widgets, portfolio analysis, and market monitoring solutions. With robust API endpoints, webhook notifications, and flexible pricing plans, Stream.Estate empowers businesses to integrate accurate property data quickly and reliably.
image: https://stream.estate/img/logo-dark.png
json_schemas:
- name: PricePerMeterCollection
  property_count: 4
  slug: stream-estate-price-per-meter-collection
- name: PropertyCollection
  property_count: 4
  slug: stream-estate-property-collection
- name: PropertyDocument
  property_count: 30
  slug: stream-estate-property-document
- name: SearchCollection
  property_count: 4
  slug: stream-estate-search-collection
- name: SearchInput
  property_count: 40
  slug: stream-estate-search-input
- name: Search
  property_count: 42
  slug: stream-estate-search
jsonld:
- class_count: 25
  name: Stream Estate Context
  property_count: 128
  slug: stream-estate-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.stream.estate.
  name: stream-estate MCP Server
  slug: stream-estate-mcp-yml
modified: '2026-10-31'
name: stream-estate
nav: Providers
network: true
overview: 'stream-estate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Indicators API, Properties API, Searches API, and 1 more. Tagged areas include Real Estate, PropTech, Data API, Market Analytics, and Valuation.


  The stream-estate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  stream-estate''s developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: stream-estate API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 6
  slug: stream-estate-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.15
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stream-estate/stream-estate-2026-11-03T143909.png
security:
- kind: authentication
  name: stream-estate Authentication
  slug: stream-estate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: stream-estate Domain Security
  slug: stream-estate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-properties
  slug: stream-estate-search-properties
  url: https://artifacts.apis.io/stream-estate/skills/stream-estate-search-properties.md
slug: stream-estate
tags:
- Real Estate
- PropTech
- Data API
- Market Analytics
- Valuation
website: https://stream.estate/
---
