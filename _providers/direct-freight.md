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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Direct Freight Agentic Access
  operation_count: 41
  slug: direct-freight-agentic-access
  summary_line: 41 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.directfreight.com/v1
  baseurl_source: declared
  description: The boards API from Direct Freight — 5 operation(s) for boards.
  name: Direct Freight Boards API
  slug: direct-freight-boards-api
- baseURL: https://api.directfreight.com/v1
  baseurl_source: declared
  description: The end_user_authentications API from Direct Freight — 11 operation(s) for end_user_authentications.
  name: Direct Freight End User Authentications API
  slug: direct-freight-end-user-authentications-api
- baseURL: https://api.directfreight.com/v1
  baseurl_source: declared
  description: The locations API from Direct Freight — 2 operation(s) for locations.
  name: Direct Freight Locations API
  slug: direct-freight-locations-api
- baseURL: https://api.directfreight.com/v1
  baseurl_source: declared
  description: The postings API from Direct Freight — 2 operation(s) for postings.
  name: Direct Freight Postings API
  slug: direct-freight-postings-api
- baseURL: https://api.directfreight.com/v1
  baseurl_source: declared
  description: The profiles API from Direct Freight — 2 operation(s) for profiles.
  name: Direct Freight Profiles API
  slug: direct-freight-profiles-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/direct-freight/capabilities/direct-freight-capability-edges.yml
  title: Direct Freight Business Capability Map
  type: CapabilityMap
  url: capabilities/direct-freight-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/direct-freight/agentic-access/direct-freight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/direct-freight-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/direct-freight/rules/direct-freight-rules.yml
  title: ''
  type: Spectral
  url: rules/direct-freight-rules.yml
- group: design
  href: https://artifacts.apis.io/direct-freight/vocabulary/direct-freight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/direct-freight-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/direct-freight/data-model/direct-freight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/direct-freight-data-model.yml
- group: design
  href: https://artifacts.apis.io/direct-freight/errors/direct-freight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/direct-freight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/direct-freight/conformance/direct-freight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/direct-freight-conformance.yml
- group: other
  href: https://artifacts.apis.io/direct-freight/hosts/direct-freight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/direct-freight-hosts.yml
- group: other
  href: https://artifacts.apis.io/direct-freight/vendors/direct-freight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/direct-freight-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.directfreight.com/home/help/video/?saved_searches=1
- group: company
  title: ''
  type: Newsroom
  url: https://www.directfreight.com/home/boards/find/loads/FlatBed/Pennsylvania/Media
- group: start
  title: ''
  type: Login
  url: https://www.directfreight.com/home/user/login
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.directfreight.com/
- group: auth
  href: https://artifacts.apis.io/direct-freight/authentication/direct-freight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/direct-freight-authentication.yml
- group: auth
  href: https://artifacts.apis.io/direct-freight/security/direct-freight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/direct-freight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://directfreight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.directfreight.com/home/
- group: company
  title: ''
  type: Blog
  url: https://www.directfreight.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.directfreight.com/home/policies/directfreight_privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.directfreight.com/home/policies/directfreight_terms.html
created: '2026-11-15'
description: Direct Freight operates a free load board platform connecting truck drivers, freight brokers, shippers, and owner‑operators. The service offers tools such as load searching, freight rate calculators, profit calculators, mileage calculators, and a blog with industry insights. Users can post loads or trucks, view recent searches, and access resources like the Federal Motor Carrier Database, fuel price data, and quick‑pay options. Direct Freight aims to simplify freight logistics and improve profitability for its community.
layout: provider
modified: '2026-11-15'
name: Direct Freight
nav: Providers
network: true
overview: 'Direct Freight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Boards API, End User Authentications API, Locations API, and 2 more. Tagged areas include Load Board, Freight Brokers, Shippers, Carrier, and Owner Operators.


  The Direct Freight catalog on APIs.io includes 1 Spectral governance ruleset.


  Direct Freight''s developer surface includes support, API reference, authentication, documentation, engineering blog, and 15 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Direct Freight API Rules
  rule_count: 24
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 4
  slug: direct-freight-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 34.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 50.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Direct Freight Authentication
  slug: direct-freight-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Direct Freight Domain Security
  slug: direct-freight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: direct-freight
tags:
- Load Board
- Freight Brokers
- Shippers
- Carrier
- Owner Operators
- Freight Rate Tool
- Mileage Calculator
website: https://directfreight.com/
---
