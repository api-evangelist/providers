---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US Senate Agentic Access
  operation_count: 14
  slug: us-senate-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://lda.senate.gov/api/v1
  baseurl_source: spec
  description: Clients on whose behalf lobbying is conducted
  name: US Senate Clients API
  slug: us-senate-clients-api
- baseURL: https://lda.senate.gov/api/v1
  baseurl_source: spec
  description: Reference data — filing types, issue codes, government entities, etc.
  name: US Senate Constants API
  slug: us-senate-constants-api
- baseURL: https://lda.senate.gov/api/v1
  baseurl_source: spec
  description: Semi-annual campaign contribution reports (LD-203)
  name: US Senate Contributions API
  slug: us-senate-contributions-api
- baseURL: https://lda.senate.gov/api/v1
  baseurl_source: spec
  description: Lobbying disclosure filings (LD-1, LD-2, LD-203)
  name: US Senate Filings API
  slug: us-senate-filings-api
- baseURL: https://lda.senate.gov/api/v1
  baseurl_source: spec
  description: Individual lobbyist records
  name: US Senate Lobbyists API
  slug: us-senate-lobbyists-api
- baseURL: https://lda.senate.gov/api/v1
  baseurl_source: spec
  description: Lobbying firm and self-employed lobbyist registrations
  name: US Senate Registrants API
  slug: us-senate-registrants-api
artifact_total: 26
collections:
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) Clients API
  slug: open-us-senate-clients-api
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) Clients Constants API
  slug: open-us-senate-constants-api
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) Clients Contributions API
  slug: open-us-senate-contributions-api
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) Clients Filings API
  slug: open-us-senate-filings-api
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) API
  slug: open-us-senate-lda
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) Clients Lobbyists API
  slug: open-us-senate-lobbyists-api
- collection_type: open
  name: US Senate Lobbying Disclosure Act (LDA) Clients Registrants API
  slug: open-us-senate-registrants-api
common:
- group: commercial
  href: https://artifacts.apis.io/us-senate/plans/us-senate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-senate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-senate/rate-limits/us-senate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-senate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-senate/finops/us-senate-finops.yml
  title: ''
  type: FinOps
  url: finops/us-senate-finops.yml
- group: agent
  href: https://artifacts.apis.io/us-senate/agentic-access/us-senate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-senate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-senate/security/us-senate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-senate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/us-senate/authentication/us-senate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/us-senate-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ussenate
created: '2024-12-03'
description: The United States Senate is one of the two chambers of Congress, responsible for representing the interests of the individual states and ensuring that federal legislation is passed in a fair and representative manner. The Senate plays a crucial role in the legislative process, with its members debating and voting on bills and resolutions that affect the country as a whole. The Senate also administers the Lobbying Disclosure Act (LDA) reporting system, which requires lobbyists and lobbying firms to register and report their activities, clients, and campaign contributions for public transparency.
examples:
- key_count: 2
  name: Lda Get Registrant Example
  slug: lda-get-registrant-example
- key_count: 2
  name: Lda List Filings Example
  slug: lda-list-filings-example
finops:
- has_sources: false
  method: generated
  name: US Senate Finops
  primary_unit: request
  service_category: API
  slug: us-senate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-senate.png
json_schemas:
- name: Senate LDA Lobbying Filing
  property_count: 11
  slug: us-senate-lda-filing
json_structures:
- name: US Senate Lda Filing Structure
  property_count: 0
  slug: us-senate-lda-filing-structure
jsonld:
- class_count: 4
  name: Us Senate Context
  property_count: 19
  slug: us-senate-context
layout: provider
modified: '2026-05-19'
name: US Senate
nav: Providers
network: true
overview: 'US Senate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Clients API, Constants API, Contributions API, and 3 more. Tagged areas include Federal Government, Lobbying, Government Transparency, Campaign Finance, and Open Data.


  The US Senate catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  US Senate''s developer surface includes authentication and 6 more developer resources.'
plans:
- name: US Senate Plans Pricing
  plan_count: 3
  slug: us-senate-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: US Senate Rate Limits
  slug: us-senate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Senate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: us-senate-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: US Senate API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 3
  slug: us-senate-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.3
      score: 15.7
      weight: 0.15
    base: 28.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.09
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/us-senate/us-senate-2026-06-20T200626.png
security:
- kind: authentication
  name: US Senate Authentication
  slug: us-senate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: US Senate Domain Security
  slug: us-senate-domain-security
  summary_line: DNSSEC · DMARC
slug: us-senate
tags:
- Federal Government
- Lobbying
- Government Transparency
- Campaign Finance
- Open Data
---
