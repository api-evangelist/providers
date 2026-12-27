---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official-source financial data for Korea, the US, Japan, Taiwan and Europe — statements, segments, valuation, peers and adjusted prices — over plain GET.
  name: FinBridge
  slug: finbridge
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/gronox-kr/plans/gronox-kr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gronox-kr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gronox-kr/rules/gronox-kr-rules.yml
  title: ''
  type: Spectral
  url: rules/gronox-kr-rules.yml
- group: design
  href: https://artifacts.apis.io/gronox-kr/json-ld/gronox-kr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gronox-kr-context.jsonld
- group: design
  href: https://artifacts.apis.io/gronox-kr/vocabulary/gronox-kr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gronox-kr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gronox-kr/data-model/gronox-kr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gronox-kr-data-model.yml
- group: design
  href: https://artifacts.apis.io/gronox-kr/errors/gronox-kr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gronox-kr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gronox-kr/conformance/gronox-kr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gronox-kr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gronox-kr/llms/gronox-kr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gronox-kr-llms.txt
- group: agent
  href: https://artifacts.apis.io/gronox-kr/well-known/gronox-kr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gronox-kr-well-known.yml
- group: other
  href: https://artifacts.apis.io/gronox-kr/hosts/gronox-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gronox-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/gronox-kr/vendors/gronox-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gronox-kr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finbridge.gronox.kr/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://finbridge.gronox.kr/pricing
- group: auth
  href: https://artifacts.apis.io/gronox-kr/security/gronox-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gronox-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gronox.kr/
created: '2026-11-10'
description: 'GRONOX wires business data into AI — filings, your site, a shop’s photos — and secures every connection: FinBridge, GRONOX PQ, AdOneCut. It provides quantum-safe connections to AI, enabling secure data integration for enterprises.'
image: https://www.gronox.kr/og/en/home.png
jsonld:
- class_count: 1
  name: Gronox Kr Context
  property_count: 1
  slug: gronox-kr-context
layout: provider
modified: '2026-11-10'
name: GRONOX
nav: Providers
network: true
overview: 'GRONOX publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Quantum-Safe, Data Integration, and Enterprise.


  The GRONOX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GRONOX''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: GRONOX Plans Pricing
  plan_count: 5
  slug: gronox-kr-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: GRONOX API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: gronox-kr-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gronox-kr/gronox-kr-2026-12-08T213353.png
security:
- kind: domain-security
  name: GRONOX Domain Security
  slug: gronox-kr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gronox-kr
tags:
- Company
- Artificial Intelligence
- Quantum-Safe
- Data Integration
- Enterprise
- Security
website: https://gronox.kr/
---
