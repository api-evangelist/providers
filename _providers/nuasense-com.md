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
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NuaSense Agentic Access
  operation_count: 69
  slug: nuasense-com-agentic-access
  summary_line: 69 operations
api_count: 1
apis:
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: 'Ready-made analyses: Analysis — measured answers, no forecast'
  name: NuaSense Analysis Analysis API
  slug: nuasense-com-analysis-analysis-api
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: 'Ready-made analyses: Demand — where the season and the buying are'
  name: NuaSense Analysis Demand API
  slug: nuasense-com-analysis-demand-api
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: 'Ready-made analyses: News & signals'
  name: NuaSense Analysis News API
  slug: nuasense-com-analysis-news-api
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: 'Ready-made analyses: Prices — what things cost, where, and when'
  name: NuaSense Analysis Prices API
  slug: nuasense-com-analysis-prices-api
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: What this key reaches
  name: NuaSense Catalog API
  slug: nuasense-com-catalog-api
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: Your own stations, probes and fields, and what is computed from them
  name: NuaSense Farm API
  slug: nuasense-com-farm-api
- baseURL: https://api.nuasense.com
  baseurl_source: declared
  description: East African market, satellite and food-security layers
  name: NuaSense Market API
  slug: nuasense-com-market-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/nuasense-com/capabilities/nuasense-com-capability-edges.yml
  title: NuaSense Business Capability Map
  type: CapabilityMap
  url: capabilities/nuasense-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuasense-com/agentic-access/nuasense-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuasense-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nuasense-com/rules/nuasense-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nuasense-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nuasense-com/json-ld/nuasense-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuasense-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuasense-com/vocabulary/nuasense-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuasense-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nuasense-com/data-model/nuasense-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuasense-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nuasense-com/errors/nuasense-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuasense-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nuasense-com/conformance/nuasense-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuasense-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuasense-com/llms/nuasense-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuasense-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nuasense-com/hosts/nuasense-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuasense-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuasense-com/vendors/nuasense-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuasense-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nuasense-com/authentication/nuasense-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuasense-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nuasense-com/security/nuasense-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuasense-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuasense.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nuasense.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.nuasense.com/api/nuasense/v1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuasense.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuasense.com/terms/
- group: company
  title: ''
  type: Blog
  url: https://nuasense.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://nuasense.com/support/
created: '2026-11-19'
description: NuaSense provides smart sensor solutions for agriculture in Kenya, delivering real‑time soil, water, and air data via LoRaWAN networks. Their platform offers dashboards, WhatsApp/SMS alerts, and API access to help farms increase yields, optimise fertilizer use, and manage water resources efficiently.
image: https://nuasense.com/wp-content/uploads/2026/02/NuaSense-Dashboard-1-scaled.png
jsonld:
- class_count: 1
  name: Nuasense Com Context
  property_count: 3
  slug: nuasense-com-context
layout: provider
modified: '2026-11-19'
name: NuaSense
nav: Providers
network: true
overview: 'NuaSense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analysis Analysis API, Analysis Demand API, Analysis News API, and 4 more. Tagged areas include Agriculture, IoT, Sensors, Data Analytics, and Kenya.


  The NuaSense catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NuaSense''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 15 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: NuaSense API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: nuasense-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 36.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 62.5
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: NuaSense Authentication
  slug: nuasense-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NuaSense Domain Security
  slug: nuasense-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuasense-com
tags:
- Agriculture
- IoT
- Sensors
- Data Analytics
- Kenya
- Company
website: https://nuasense.com/
---
