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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Calculator API providing endpoints for various Kazakhstani calculations.
  name: KzCalc API
  slug: kzcalc-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kzcalc-com/llms/kzcalc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kzcalc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kzcalc-com/hosts/kzcalc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kzcalc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kzcalc-com/vendors/kzcalc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kzcalc-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kzcalc.com/kk/mcp/terms/
- group: operate
  title: ''
  type: Support
  url: https://kzcalc.com/kk/mcp/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kzcalc.com/kk/mcp/privacy/
- group: auth
  href: https://artifacts.apis.io/kzcalc-com/security/kzcalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kzcalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kzcalc.com/
coverage:
  checked: '2026-11-14'
  detail: Documentation pages are rendered via JavaScript and contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://kzcalc.com/kk/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: KzCalc provides free, ad‑free online calculators for Kazakhstani citizens, educators and professionals. It offers family, social assistance, maternity, salary, teacher, and tax calculations based on Kazakhstan law and official formulas, all performed locally in the browser without data transmission.
image: https://kzcalc.com/og/kzcalc-og-ru-v1.png
layout: provider
modified: '2026-11-14'
name: KzCalc
nav: Providers
network: true
overview: 'KzCalc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Calculator, Kazakhstan, Finance, Education, and Government.


  KzCalc''s developer surface includes support and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kazakhstan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kzcalc-com/kzcalc-com-2026-12-08T223724.png
security:
- kind: domain-security
  name: KzCalc Domain Security
  slug: kzcalc-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: kzcalc-com
tags:
- Calculator
- Kazakhstan
- Finance
- Education
- Government
website: https://kzcalc.com/
---
