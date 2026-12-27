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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TastyRock Agentic Access
  operation_count: 17
  slug: tastyrock-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://tastyrock.com
  baseurl_source: declared
  description: 'Items and prices. Every item the Steam Community Market lists for the games we track: CS2, Dota 2, TF2, Rust, Steam trading cards, backgrounds, emoticons and more. Steam lowest prices are refreshed th'
  name: TastyRock Items API
  slug: tastyrock-items-api
- baseURL: https://tastyrock.com
  baseurl_source: declared
  description: Market reports and more. Monthly Steam market reports, the seller race and the current seller fees.
  name: TastyRock Market API
  slug: tastyrock-market-api
- baseURL: https://tastyrock.com
  baseurl_source: declared
  description: 'Stores and items on sale. Live P2P stores on TastyRock: what each seller has, how they are rated and their recent verified deals.'
  name: TastyRock Stores API
  slug: tastyrock-stores-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/tastyrock/agentic-access/tastyrock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tastyrock-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tastyrock/rules/tastyrock-rules.yml
  title: ''
  type: Spectral
  url: rules/tastyrock-rules.yml
- group: design
  href: https://artifacts.apis.io/tastyrock/json-ld/tastyrock-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tastyrock-context.jsonld
- group: design
  href: https://artifacts.apis.io/tastyrock/vocabulary/tastyrock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tastyrock-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tastyrock/data-model/tastyrock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tastyrock-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tastyrock/authentication/tastyrock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tastyrock-authentication.yml
- group: design
  href: https://artifacts.apis.io/tastyrock/errors/tastyrock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tastyrock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tastyrock/conformance/tastyrock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tastyrock-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tastyrock/llms/tastyrock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tastyrock-llms.txt
- group: other
  href: https://artifacts.apis.io/tastyrock/hosts/tastyrock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tastyrock-hosts.yml
- group: other
  href: https://artifacts.apis.io/tastyrock/vendors/tastyrock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tastyrock-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tastyrock.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tastyrock.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/tastyrock/security/tastyrock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tastyrock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tastyrock.com
- group: docs
  title: ''
  type: Documentation
  url: https://tastyrock.com/projects/marketplace/api
created: '2026-12-05'
description: TastyRock Inc. operates a free public JSON price API for Counter‑Strike 2 Steam items, providing daily price history and seller asks without requiring an API key. The marketplace lets players buy and sell items using card or crypto, with payments held until trades are verified on Steam.
image: https://tastyrock.com/og/tastyrock-v3.png
jsonld:
- class_count: 1
  name: Tastyrock Context
  property_count: 3
  slug: tastyrock-context
layout: provider
modified: '2026-12-05'
name: TastyRock
nav: Providers
network: true
overview: 'TastyRock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Items API, Market API, and Stores API. Tagged areas include Marketplace, Steam, P2P, Music, and Recording.


  The TastyRock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TastyRock''s developer surface includes authentication, documentation, and 14 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: TastyRock API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: tastyrock-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 39.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.8
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 35.6
    contract_quality: 65.9
    developer_ergonomics: 20.9
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: TastyRock Authentication
  slug: tastyrock-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TastyRock Domain Security
  slug: tastyrock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tastyrock
tags:
- Marketplace
- Steam
- P2P
- Music
- Recording
website: https://tastyrock.com
---
