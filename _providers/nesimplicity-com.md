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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nesimplicity-com/llms/nesimplicity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nesimplicity-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nesimplicity-com/hosts/nesimplicity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nesimplicity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nesimplicity-com/vendors/nesimplicity-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nesimplicity-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nesimplicity.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nesimplicity.com/privacy/
- group: auth
  href: https://artifacts.apis.io/nesimplicity-com/security/nesimplicity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nesimplicity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nesimplicity.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://nesimplicity.com/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: SimpliCity Real Estate is a Lincoln, Nebraska based real estate agency offering VA loans, first homes, move‑up plans, and personalized consultation services. Founded in 2015, the company serves Lincoln and surrounding counties, providing listings, market insights, and a dedicated agent portal for buyers and sellers.
image: https://nesimplicity.com/wp-content/themes/simplicity/assets/img/logo.png
layout: provider
modified: '2026-11-19'
name: SimpliCity Real Estate
nav: Providers
network: true
overview: SimpliCity Real Estate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Agency, Lincoln, Nebraska, and VAloans.
random_paper: 30
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SimpliCity Real Estate Domain Security
  slug: nesimplicity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nesimplicity-com
tags:
- Real Estate
- Agency
- Lincoln
- Nebraska
- VAloans
- Home Buying
website: https://nesimplicity.com/
---
