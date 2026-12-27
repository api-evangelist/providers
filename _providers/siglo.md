---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/siglo/plans/siglo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siglo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/siglo/hosts/siglo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/siglo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/siglo/security/siglo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siglo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siglo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://siglo.com/cambioprecios/
- group: operate
  title: ''
  type: Support
  url: https://siglo.com/faqs
- group: start
  title: ''
  type: Login
  url: https://siglo.com/user/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siglo.com/media/pdf/terminos-y-condiciones-siglo-redes.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siglo.com/media/pdf/ap_v1.pdf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://siglo.com/derechos-arco
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SigloCom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/siglointernet/
coverage:
  checked: '2026-12-23'
  detail: Siglo is a Mexican prepaid home-internet ISP whose site (siglo.com) offers only consumer recharge, FAQ, legal and account pages; it links no docs, API reference or developer program, siglo.com/llms.txt and /robots.txt 404, and dashboard.siglo.com is an internal "Risk Dashboard" SPA shell.
  evidence:
  - status: 200
    url: https://siglo.com/
  - status: 404
    url: https://siglo.com/llms.txt
  - status: 200
    url: https://dashboard.siglo.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Siglo (Siglo Redes) is a Y Combinator-backed Mexican internet service provider selling prepaid fixed-wireless home internet with no forced term: customers recharge 7, 15, 30-day, six-month or annual packages for unlimited data at up to 100 Mbps, paying in cash at OXXO, Walmart and Bodega Aurrera, by bank transfer, by card or through SigloPay over WhatsApp. It operates from Mexico City and publishes no public developer API.'
layout: provider
modified: '2026-12-23'
name: Siglo
nav: Providers
network: true
overview: 'Siglo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet Service Provider, Telecommunications, Broadband, and Mexico.


  Siglo''s developer surface includes pricing, support, and 10 more developer resources.'
plans:
- name: Siglo Plans Pricing
  plan_count: 5
  slug: siglo-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Siglo Domain Security
  slug: siglo-domain-security
  summary_line: TLSv1.3
slug: siglo
tags:
- Company
- Internet Service Provider
- Telecommunications
- Broadband
- Mexico
- Prepaid
website: https://siglo.com/
---
