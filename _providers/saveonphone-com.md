---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SaveOnPhone Agentic Access
  operation_count: 7
  slug: saveonphone-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- description: The Articles API from SaveOnPhone — 1 operation(s) for articles.
  name: SaveOnPhone Articles API
  slug: saveonphone-com-articles-api
- description: The Carriers API from SaveOnPhone — 1 operation(s) for carriers.
  name: SaveOnPhone Carriers API
  slug: saveonphone-com-carriers-api
- description: The Comparisons API from SaveOnPhone — 1 operation(s) for comparisons.
  name: SaveOnPhone Comparisons API
  slug: saveonphone-com-comparisons-api
- description: The Health API from SaveOnPhone — 1 operation(s) for health.
  name: SaveOnPhone Health API
  slug: saveonphone-com-health-api
- description: The Plans API from SaveOnPhone — 3 operation(s) for plans.
  name: SaveOnPhone Plans API
  slug: saveonphone-com-plans-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/saveonphone-com/agentic-access/saveonphone-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saveonphone-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saveonphone-com/rules/saveonphone-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saveonphone-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saveonphone-com/json-ld/saveonphone-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saveonphone-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/saveonphone-com/vocabulary/saveonphone-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saveonphone-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/saveonphone-com/data-model/saveonphone-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saveonphone-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/saveonphone-com/errors/saveonphone-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saveonphone-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saveonphone-com/conformance/saveonphone-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saveonphone-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saveonphone-com/llms/saveonphone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saveonphone-com-llms.txt
- group: other
  href: https://artifacts.apis.io/saveonphone-com/hosts/saveonphone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saveonphone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saveonphone-com/vendors/saveonphone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saveonphone-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://saveonphone.com/plans/
- group: company
  title: ''
  type: Newsroom
  url: https://saveonphone.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://saveonphone.com/guides/
- group: auth
  href: https://artifacts.apis.io/saveonphone-com/security/saveonphone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saveonphone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saveonphone.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://saveonphone.com/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saveonphone.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saveonphone.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://saveonphone.com/contact/
- group: company
  title: ''
  type: About
  url: https://saveonphone.com/about/
created: '2026-11-23'
description: SaveOnPhone is an independent consumer resource that has been comparing cell phone plans in the United States since 1998. It provides a comprehensive plan finder, carrier information, news, FAQs, and methodology guides to help users understand pricing, data allowances, and network options. Over 28 years, SaveOnPhone has become a trusted source for unbiased mobile plan comparisons, offering tools and editorial content to simplify the decision‑making process for consumers.
json_schemas:
- name: ComparisonRequest
  property_count: 4
  slug: saveonphone-com-comparison-request
- name: SearchCriteria
  property_count: 15
  slug: saveonphone-com-search-criteria
jsonld:
- class_count: 5
  name: Saveonphone Com Context
  property_count: 24
  slug: saveonphone-com-context
layout: provider
modified: '2026-11-23'
name: SaveOnPhone
nav: Providers
network: true
overview: 'SaveOnPhone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Articles API, Carriers API, Comparisons API, and 2 more. Tagged areas include Telecommunications, Consumer, Mobile, Comparison, and US.


  The SaveOnPhone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SaveOnPhone''s developer surface includes pricing, documentation, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: SaveOnPhone API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: saveonphone-com-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.2
    catalog_earned_first_party: 0.0
    catalog_gap: 62.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 52.4
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SaveOnPhone Domain Security
  slug: saveonphone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saveonphone-com
tags:
- Telecommunications
- Consumer
- Mobile
- Comparison
- US
website: https://saveonphone.com/
---
