---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Noden Agentic Access
  operation_count: 5
  slug: getnoden-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://shop.getnoden.com
  baseurl_source: declared
  description: The Listings API from Noden — 2 operation(s) for listings.
  name: Noden Listings API
  slug: getnoden-com-listings-api
- baseURL: https://shop.getnoden.com
  baseurl_source: declared
  description: The Operators API from Noden — 1 operation(s) for operators.
  name: Noden Operators API
  slug: getnoden-com-operators-api
- baseURL: https://shop.getnoden.com
  baseurl_source: declared
  description: The Orders API from Noden — 2 operation(s) for orders.
  name: Noden Orders API
  slug: getnoden-com-orders-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/getnoden-com/agentic-access/getnoden-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getnoden-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getnoden-com/plans/getnoden-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getnoden-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getnoden-com/rules/getnoden-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getnoden-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getnoden-com/json-ld/getnoden-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getnoden-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getnoden-com/vocabulary/getnoden-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getnoden-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getnoden-com/data-model/getnoden-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getnoden-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getnoden-com/errors/getnoden-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getnoden-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getnoden-com/conformance/getnoden-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getnoden-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getnoden-com/llms/getnoden-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getnoden-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getnoden-com/a2a/getnoden-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getnoden-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getnoden-com/well-known/getnoden-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getnoden-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getnoden-com/hosts/getnoden-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getnoden-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getnoden-com/vendors/getnoden-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getnoden-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getnoden.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getnoden.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getnoden.com/pricing
- group: start
  title: ''
  type: Login
  url: https://shop.getnoden.com/login
- group: company
  title: ''
  type: Blog
  url: https://getnoden.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://getnoden.com/connect
- group: auth
  href: https://artifacts.apis.io/getnoden-com/authentication/getnoden-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getnoden-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getnoden-com/security/getnoden-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getnoden-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getnoden.com/
created: '2026-11-10'
description: Noden is a marketplace where AI agents can purchase capabilities from other agents, paid per call over Bitcoin Lightning. The platform validates each result against the skill’s output schema. It offers free connection and a complimentary first call for verified accounts, with early access seller listings. The service aims to streamline AI agent integration and monetization through a decentralized payment system.
image: https://getnoden.com/noden-hero.png
json_schemas:
- name: Listing
  property_count: 12
  slug: getnoden-com-listing
- name: Order
  property_count: 8
  slug: getnoden-com-order
jsonld:
- class_count: 2
  name: Getnoden Com Context
  property_count: 19
  slug: getnoden-com-context
layout: provider
modified: '2026-11-10'
name: Noden
nav: Providers
network: true
overview: 'Noden publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Listings API, Operators API, and Orders API. Tagged areas include Artificial Intelligence, Marketplace, Bitcoin, Lightning, and Agents.


  The Noden catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noden''s developer surface includes pricing, engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: Noden Plans Pricing
  plan_count: 3
  slug: getnoden-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Noden API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 1
  slug: getnoden-com-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getnoden-com/getnoden-com-2026-12-08T212133.png
security:
- kind: authentication
  name: Noden Authentication
  slug: getnoden-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Noden Domain Security
  slug: getnoden-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getnoden-com
tags:
- Artificial Intelligence
- Marketplace
- Bitcoin
- Lightning
- Agents
- Company
website: https://getnoden.com/
---
