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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SoldStack Agentic Access
  operation_count: 3
  slug: soldstack-dev-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://soldstack.dev
  baseurl_source: declared
  description: The comps API from SoldStack — 2 operation(s) for comps.
  name: SoldStack Comps API
  slug: soldstack-dev-comps-api
- baseURL: https://soldstack.dev
  baseurl_source: declared
  description: The values API from SoldStack — 1 operation(s) for values.
  name: SoldStack Values API
  slug: soldstack-dev-values-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/soldstack-dev/capabilities/soldstack-dev-capability-edges.yml
  title: SoldStack Business Capability Map
  type: CapabilityMap
  url: capabilities/soldstack-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soldstack-dev/agentic-access/soldstack-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soldstack-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/soldstack-dev/plans/soldstack-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soldstack-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/soldstack-dev/rules/soldstack-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/soldstack-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/soldstack-dev/json-ld/soldstack-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soldstack-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/soldstack-dev/vocabulary/soldstack-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soldstack-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soldstack-dev/data-model/soldstack-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soldstack-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/soldstack-dev/errors/soldstack-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soldstack-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soldstack-dev/conformance/soldstack-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soldstack-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soldstack-dev/llms/soldstack-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soldstack-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/soldstack-dev/hosts/soldstack-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soldstack-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soldstack.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://soldstack.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soldstack.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://soldstack.dev/changelog
- group: auth
  href: https://artifacts.apis.io/soldstack-dev/authentication/soldstack-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soldstack-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soldstack-dev/security/soldstack-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldstack-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soldstack.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://soldstack.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://soldstack.dev/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://soldstack.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://soldstack.dev/docs#quickstart
created: '2026-11-24'
description: SoldStack provides an API that returns sold price data for secondhand clothing, shoes, bags, and a wide range of other items such as home, kitchen, electronics, games, pets, beauty and jewelry. The service aggregates marketplace data to deliver median price, days to sell, net after fees and a buy or pass verdict for each product, supporting Poshmark US and Canada. This enables developers to integrate real‑time resale market insights into their applications.
image: https://soldstack.dev/og/page/home.png
json_schemas:
- name: SoldResponse
  property_count: 10
  slug: soldstack-dev-sold-response
- name: ValueRequest
  property_count: 7
  slug: soldstack-dev-value-request
- name: ValueResponse
  property_count: 18
  slug: soldstack-dev-value-response
- name: VerdictResponse
  property_count: 21
  slug: soldstack-dev-verdict-response
jsonld:
- class_count: 23
  name: Soldstack Dev Context
  property_count: 124
  slug: soldstack-dev-context
layout: provider
modified: '2026-11-24'
name: SoldStack
nav: Providers
network: true
overview: 'SoldStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Comps API and Values API. Tagged areas include Marketplace, Fashion, Resale, and Data.


  The SoldStack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoldStack''s developer surface includes changelog, authentication, documentation, pricing, API reference, getting-started guide, and 16 more developer resources.'
plans:
- name: SoldStack Plans Pricing
  plan_count: 4
  slug: soldstack-dev-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SoldStack API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: soldstack-dev-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SoldStack Authentication
  slug: soldstack-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SoldStack Domain Security
  slug: soldstack-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soldstack-dev
tags:
- Marketplace
- Fashion
- Resale
- Data
website: https://soldstack.dev/
---
