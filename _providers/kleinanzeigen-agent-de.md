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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: kleinanzeigen-agent-de Agentic Access
  operation_count: 14
  slug: kleinanzeigen-agent-de-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://api.kleinanzeigen-agent.de/api/v2/kleinanzeigen
  baseurl_source: declared
  description: The Ads API from kleinanzeigen-agent-de — 4 operation(s) for ads.
  name: kleinanzeigen-agent-de Ads API
  phrasing_intents:
  - id: getKleinanzeigenAd
    intent: Get the details of a live ad
    question: What does a live Kleinanzeigen ad contain?
  - id: getKleinanzeigenAdStatus
    intent: Check the status of a live ad
    question: Is a live ad still active?
  - id: getKleinanzeigenSimilarAds
    intent: Find ads similar to one
    question: Which other ads are similar to this one?
  - id: getKleinanzeigenAdSellerAds
    intent: List other ads from an ad's seller
    question: What other ads has the same seller posted?
  phrasing_ops: 4
  slug: kleinanzeigen-agent-de-ads-api
- baseURL: https://api.kleinanzeigen-agent.de/api/v2/kleinanzeigen
  baseurl_source: declared
  description: The Categories API from kleinanzeigen-agent-de — 3 operation(s) for categories.
  name: kleinanzeigen-agent-de Categories API
  phrasing_intents:
  - id: listKleinanzeigenCategories
    intent: List the Kleinanzeigen category tree
    question: What categories and subcategories does Kleinanzeigen have?
  - id: getKleinanzeigenCategoryMetadata
    intent: Get metadata for a category
    question: What does a Kleinanzeigen category contain, like its name and description?
  - id: getKleinanzeigenCategorySearchMetadata
    intent: Get searchable attributes of a category
    question: Which attributes can I search listings in a category by?
  phrasing_ops: 3
  slug: kleinanzeigen-agent-de-categories-api
- baseURL: https://api.kleinanzeigen-agent.de/api/v2/kleinanzeigen
  baseurl_source: declared
  description: The History API from kleinanzeigen-agent-de — 1 operation(s) for history.
  name: kleinanzeigen-agent-de History API
  phrasing_intents:
  - id: searchKleinanzeigenHistory
    intent: Search the recorded Kleinanzeigen listing archive
    question: Can I search the archive of recorded Kleinanzeigen listings by title?
  phrasing_ops: 1
  slug: kleinanzeigen-agent-de-history-api
- baseURL: https://api.kleinanzeigen-agent.de/api/v2/kleinanzeigen
  baseurl_source: declared
  description: The Locations API from kleinanzeigen-agent-de — 2 operation(s) for locations.
  name: kleinanzeigen-agent-de Locations API
  phrasing_intents:
  - id: searchKleinanzeigenLocations
    intent: Search Kleinanzeigen locations
    question: How do I find Kleinanzeigen locations by name or coordinates?
  - id: getKleinanzeigenLocation
    intent: Get a Kleinanzeigen location
    question: How do I look up one Kleinanzeigen location by its ID?
  phrasing_ops: 2
  slug: kleinanzeigen-agent-de-locations-api
- baseURL: https://api.kleinanzeigen-agent.de/api/v2/kleinanzeigen
  baseurl_source: declared
  description: The Search API from kleinanzeigen-agent-de — 2 operation(s) for search.
  name: kleinanzeigen-agent-de Search API
  phrasing_intents:
  - id: searchKleinanzeigen
    intent: Search live Kleinanzeigen listings
    question: How do I find a used car for sale on Kleinanzeigen near a location?
  - id: getKleinanzeigenSearchCategoryCounts
    intent: Count listings per category
    question: How many listings are in each category for a search term?
  phrasing_ops: 2
  slug: kleinanzeigen-agent-de-search-api
- baseURL: https://api.kleinanzeigen-agent.de/api/v2/kleinanzeigen
  baseurl_source: declared
  description: The Sellers API from kleinanzeigen-agent-de — 2 operation(s) for sellers.
  name: kleinanzeigen-agent-de Sellers API
  phrasing_intents:
  - id: getKleinanzeigenSellerProfile
    intent: Get a seller's public profile
    question: What does a particular seller's public profile look like?
  - id: getKleinanzeigenSellerAds
    intent: List a seller's live ads
    question: Which ads is a particular seller currently running?
  phrasing_ops: 2
  slug: kleinanzeigen-agent-de-sellers-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/capabilities/kleinanzeigen-agent-de-capability-edges.yml
  title: kleinanzeigen-agent-de Business Capability Map
  type: CapabilityMap
  url: capabilities/kleinanzeigen-agent-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/agentic-access/kleinanzeigen-agent-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kleinanzeigen-agent-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/rules/kleinanzeigen-agent-de-rules.yml
  title: ''
  type: Spectral
  url: rules/kleinanzeigen-agent-de-rules.yml
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/json-ld/kleinanzeigen-agent-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kleinanzeigen-agent-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/vocabulary/kleinanzeigen-agent-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kleinanzeigen-agent-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/data-model/kleinanzeigen-agent-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kleinanzeigen-agent-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/conventions/kleinanzeigen-agent-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kleinanzeigen-agent-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/authentication/kleinanzeigen-agent-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kleinanzeigen-agent-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/errors/kleinanzeigen-agent-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kleinanzeigen-agent-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/conformance/kleinanzeigen-agent-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kleinanzeigen-agent-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/llms/kleinanzeigen-agent-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kleinanzeigen-agent-de-llms.txt
- group: other
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/a2a/kleinanzeigen-agent-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kleinanzeigen-agent-de-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/mcp/kleinanzeigen-agent-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kleinanzeigen-agent-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/well-known/kleinanzeigen-agent-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kleinanzeigen-agent-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/hosts/kleinanzeigen-agent-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kleinanzeigen-agent-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/vendors/kleinanzeigen-agent-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kleinanzeigen-agent-de-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://kleinanzeigen-agent.de/webhooks
- group: start
  title: ''
  type: Sandbox
  url: https://kleinanzeigen-agent.de/app/sandbox
- group: auth
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/security/kleinanzeigen-agent-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kleinanzeigen-agent-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kleinanzeigen-agent.de/
- group: docs
  title: ''
  type: Documentation
  url: https://kleinanzeigen-agent.de/dokumentation
- group: company
  title: ''
  type: Blog
  url: https://kleinanzeigen-agent.de/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kleinanzeigen-agent.de/branchen
- group: start
  title: ''
  type: SignUp
  url: https://kleinanzeigen-agent.de/anmelden
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kleinanzeigen-agent.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kleinanzeigen-agent.de/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://kleinanzeigen-agent.de/impressum
- group: commercial
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/terms/kleinanzeigen-agent-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kleinanzeigen-agent-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/privacy/kleinanzeigen-agent-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kleinanzeigen-agent-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/eligibility/kleinanzeigen-agent-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kleinanzeigen-agent-de-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/ai-preferences/kleinanzeigen-agent-de-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kleinanzeigen-agent-de-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kleinanzeigen-agent-de/data-license/kleinanzeigen-agent-de-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kleinanzeigen-agent-de-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kleinanzeigen-agent.de/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://kleinanzeigen-agent.de/openapi.json
  - status: 401
    url: https://api.kleinanzeigen-agent.de/mcp
  - status: 200
    url: https://kleinanzeigen-agent.de/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Kleinanzeigen Agent provides a RESTful API that gives developers real-time access to German classified ads data. The API enables search, detailed ad retrieval, seller information, category and location queries, as well as webhook notifications for new listings. It supports API-Key authentication, offers rate-limited credits, and is used for price comparison, market analysis, and automation without the need for custom scraping. Documentation, quick-start guides, and SDKs are available on the provider’s site.
image: https://kleinanzeigen-agent.de/_next/image?url=%2Flogo.png&w=256&q=75
json_schemas:
- name: SuccessResponse
  property_count: 4
  slug: kleinanzeigen-agent-de-success-response
jsonld:
- class_count: 2
  name: Kleinanzeigen Agent De Context
  property_count: 6
  slug: kleinanzeigen-agent-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.kleinanzeigen-agent.de.
  name: kleinanzeigen-agent-de MCP Server
  slug: kleinanzeigen-agent-de-mcp-yml
modified: '2026-10-30'
name: kleinanzeigen-agent-de
nav: Providers
network: true
overview: 'kleinanzeigen-agent-de publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ads API, Categories API, History API, and 3 more. Tagged areas include Search, Monitoring, Market Analysis, Germany, and Kleinanzeigen.


  The kleinanzeigen-agent-de catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kleinanzeigen-agent-de''s developer surface includes authentication, sandbox, documentation, engineering blog, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: kleinanzeigen-agent-de Plans Pricing
  plan_count: 0
  slug: kleinanzeigen-agent-de-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: kleinanzeigen-agent-de Rate Limits
  slug: kleinanzeigen-agent-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: kleinanzeigen-agent-de API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: kleinanzeigen-agent-de-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 44.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.53
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 41.2
    discoverability: 85.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kleinanzeigen-agent-de/kleinanzeigen-agent-de-2026-11-03T134442.png
security:
- kind: authentication
  name: kleinanzeigen-agent-de Authentication
  slug: kleinanzeigen-agent-de-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: kleinanzeigen-agent-de Domain Security
  slug: kleinanzeigen-agent-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: get-ad-details
  slug: kleinanzeigen-agent-de-get-ad-details
  url: https://artifacts.apis.io/kleinanzeigen-agent-de/skills/kleinanzeigen-agent-de-get-ad-details.md
- name: get-seller-ads
  slug: kleinanzeigen-agent-de-get-seller-ads
  url: https://artifacts.apis.io/kleinanzeigen-agent-de/skills/kleinanzeigen-agent-de-get-seller-ads.md
- name: search-listings
  slug: kleinanzeigen-agent-de-search-listings
  url: https://artifacts.apis.io/kleinanzeigen-agent-de/skills/kleinanzeigen-agent-de-search-listings.md
slug: kleinanzeigen-agent-de
tags:
- Search
- Monitoring
- Market Analysis
- Germany
- Kleinanzeigen
website: https://kleinanzeigen-agent.de/
---
