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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cashback monitoring and comparison API
  name: GotCashback API
  slug: gotcashback-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/gotcashback-com/conformance/gotcashback-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gotcashback-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gotcashback-com/llms/gotcashback-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gotcashback-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gotcashback-com/well-known/gotcashback-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gotcashback-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gotcashback-com/hosts/gotcashback-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gotcashback-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gotcashback-com/vendors/gotcashback-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gotcashback-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gotcashback.com/Terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotcashback.com/Privacy/
- group: start
  title: ''
  type: Login
  url: https://www.gotcashback.com/Accounts/Login/
- group: docs
  title: ''
  type: APIReference
  url: https://api.gotcashback.com/swagger/index.html
- group: auth
  href: https://artifacts.apis.io/gotcashback-com/security/gotcashback-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gotcashback-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gotcashback.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gotcashback.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: GotCashback.com is a cashback comparison and gift‑card discount platform that aggregates offers from hundreds of online retailers. It helps users find the highest cash‑back rates and deepest gift‑card discounts, promising savings of up to 30 % on purchases. The site provides a searchable database, detailed store reviews, and tools for tracking rewards, aiming to be a one‑stop hub for savvy shoppers looking to maximise their rebates and loyalty points across a wide range of categories.
image: https://www.gotcashback.com/assets/images/logo-1200x630.png
layout: provider
modified: '2026-11-10'
name: GotCashback
nav: Providers
network: true
overview: 'GotCashback is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cashback, Shopping, Discounts, Rewards, and Comparison.


  GotCashback''s developer surface includes API reference and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gotcashback-com/gotcashback-com-2026-12-08T212947.png
security:
- kind: domain-security
  name: GotCashback Domain Security
  slug: gotcashback-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gotcashback-com
tags:
- Cashback
- Shopping
- Discounts
- Rewards
- Comparison
- Company
website: https://gotcashback.com/
---
