---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Traiana Agentic Access
  operation_count: 26
  slug: traiana-agentic-access
  summary_line: 26 operations · 10 acting
api_count: 3
apis:
- baseURL: https://api.traiana.com/harmony/v1
  baseurl_source: spec
  description: The Allocations API from Traiana — 1 operation(s) for allocations.
  name: Traiana Allocations API
  slug: traiana-allocations-api
- baseURL: https://api.traiana.com/netlink/v1
  baseurl_source: spec
  description: The Compression API from Traiana — 1 operation(s) for compression.
  name: Traiana Compression API
  slug: traiana-compression-api
- baseURL: https://api.traiana.com/creditlink/v1
  baseurl_source: spec
  description: The Credit Limits API from Traiana — 4 operation(s) for credit limits.
  name: Traiana Credit Limits API
  slug: traiana-credit-limits-api
- baseURL: https://api.traiana.com/creditlink/v1
  baseurl_source: spec
  description: The Designation Notices API from Traiana — 1 operation(s) for designation notices.
  name: Traiana Designation Notices API
  slug: traiana-designation-notices-api
- baseURL: https://api.traiana.com/harmony/v1
  baseurl_source: spec
  description: The Give-Ups API from Traiana — 1 operation(s) for give-ups.
  name: Traiana Give-Ups API
  slug: traiana-give-ups-api
- baseURL: https://api.traiana.com/harmony/v1
  baseurl_source: spec
  description: The Matching API from Traiana — 1 operation(s) for matching.
  name: Traiana Matching API
  slug: traiana-matching-api
- baseURL: https://api.traiana.com/netlink/v1
  baseurl_source: spec
  description: The Netting API from Traiana — 3 operation(s) for netting.
  name: Traiana Netting API
  slug: traiana-netting-api
- baseURL: https://api.traiana.com/netlink/v1
  baseurl_source: spec
  description: The Settlement API from Traiana — 2 operation(s) for settlement.
  name: Traiana Settlement API
  slug: traiana-settlement-api
- baseURL: https://api.traiana.com/harmony/v1
  baseurl_source: spec
  description: The Trades API from Traiana — 3 operation(s) for trades.
  name: Traiana Trades API
  slug: traiana-trades-api
- baseURL: https://api.traiana.com/creditlink/v1
  baseurl_source: spec
  description: The Utilization API from Traiana — 1 operation(s) for utilization.
  name: Traiana Utilization API
  slug: traiana-utilization-api
artifact_total: 41
collections:
- collection_type: open
  name: Traiana Harmony CreditLink Allocations API
  slug: open-traiana-allocations-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Compression API
  slug: open-traiana-compression-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Credit Limits API
  slug: open-traiana-credit-limits-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Designation Notices API
  slug: open-traiana-designation-notices-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Give-Ups API
  slug: open-traiana-give-ups-api
- collection_type: open
  name: Traiana Harmony CreditLink API
  slug: open-traiana-harmony-creditlink
- collection_type: open
  name: Traiana Harmony NetLink API
  slug: open-traiana-harmony-netlink
- collection_type: open
  name: Traiana Harmony Trade Processing API
  slug: open-traiana-harmony-trade-processing
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Matching API
  slug: open-traiana-matching-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Netting API
  slug: open-traiana-netting-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Settlement API
  slug: open-traiana-settlement-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Trades API
  slug: open-traiana-trades-api
- collection_type: open
  name: Traiana Harmony CreditLink Allocations Utilization API
  slug: open-traiana-utilization-api
common:
- group: other
  href: https://artifacts.apis.io/traiana/capabilities/traiana-capability-edges.yml
  title: Traiana Business Capability Map
  type: CapabilityMap
  url: capabilities/traiana-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/traiana/plans/traiana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traiana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/traiana/rate-limits/traiana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traiana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/traiana/finops/traiana-finops.yml
  title: ''
  type: FinOps
  url: finops/traiana-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://osttra.com/insights/
- group: company
  title: ''
  type: Website
  url: https://www.osttra.com/
- group: agent
  href: https://artifacts.apis.io/traiana/agentic-access/traiana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traiana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/traiana/security/traiana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traiana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/traiana/authentication/traiana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traiana-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traiana
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/traiana
- group: docs
  title: Traiana Trade Lifecycle Processing
  type: Documentation
  url: https://www.cmegroup.com/services/traiana.html
- group: docs
  title: OSTTRA Trade Processing
  type: Documentation
  url: https://osttra.com/services/post-trade-processing/trade-processing/
- group: operate
  title: OSTTRA Support
  type: Support
  url: https://osttra.com/support/
- group: design
  href: https://artifacts.apis.io/traiana/rules/traiana-rules.yml
  title: ''
  type: Spectral
  url: rules/traiana-rules.yml
- group: design
  href: https://artifacts.apis.io/traiana/vocabulary/traiana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traiana-vocabulary.yml
created: '2025-01-01'
description: Traiana, part of CME Group and now operating under OSTTRA, is a leading market infrastructure technology provider offering pre-trade risk monitoring and automated post-trade processing for listed and OTC trading. Its Harmony network connects over 1,000 firms via a cloud-based platform supporting 15,000 cross-asset trading relationships and handling $2 trillion in daily transaction volume across FX, equities, equity derivatives, and exchange-traded derivatives.
examples:
- key_count: 10
  name: Traiana Get Credit Utilization Example
  slug: traiana-get-credit-utilization-example
- key_count: 4
  name: Traiana List Trades Example
  slug: traiana-list-trades-example
finops:
- has_sources: true
  method: generated
  name: Traiana Finops
  primary_unit: ''
  service_category: Post-Trade Network
  slug: traiana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/traiana.png
json_schemas:
- name: Allocation
  property_count: 10
  slug: allocation
- name: Credit Limit
  property_count: 14
  slug: credit-limit
- name: Give-Up
  property_count: 12
  slug: give-up
- name: Netting Session
  property_count: 11
  slug: netting-session
- name: Settlement
  property_count: 12
  slug: settlement
- name: Trade
  property_count: 16
  slug: trade
json_structures:
- name: Traiana Trade Structure
  property_count: 0
  slug: traiana-trade-structure
jsonld:
- class_count: 22
  name: Traiana Context
  property_count: 18
  slug: traiana-context
layout: provider
modified: '2026-10-06'
name: Traiana
nav: Providers
network: true
overview: 'Traiana publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Allocations API, Compression API, Credit Limits API, and 7 more. Tagged areas include Fintech, Foreign Exchange, Post-Trade Processing, and Risk Management.


  The Traiana catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Traiana''s developer surface includes engineering blog, authentication, documentation, support, and 12 more developer resources.'
plans:
- name: Traiana Plans Pricing
  plan_count: 1
  slug: traiana-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Traiana Rate Limits
  slug: traiana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Traiana — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: traiana-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 16
  extends: []
  name: Traiana API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 7
  slug: traiana-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 65.3
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 9.5
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/traiana/traiana-2026-06-20T195541.png
security:
- kind: authentication
  name: Traiana Authentication
  slug: traiana-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Traiana Domain Security
  slug: traiana-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: traiana
tags:
- Fintech
- Foreign Exchange
- Post-Trade Processing
- Risk Management
website: https://www.osttra.com/
---
