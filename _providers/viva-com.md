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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/viva-com/llms/viva-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viva-com-llms.txt
- group: other
  href: https://artifacts.apis.io/viva-com/hosts/viva-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viva-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/viva-com/vendors/viva-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viva-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.viva.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.viva.com/
- group: auth
  href: https://artifacts.apis.io/viva-com/security/viva-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viva-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viva.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.viva.com/en-eu/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.viva.com/en-eu/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.viva.com/en-eu/blog
- group: operate
  title: ''
  type: Support
  url: https://www.viva.com/en-eu/contact-sales-form
created: '2026-10-27'
description: Viva.com provides an all‑in‑one payments, banking and business solutions platform for European companies. It offers omnichannel payment processing, card issuing, account services, financing, and marketplace tools, enabling businesses to scale across Europe with integrated financial services.
image: https://images.prismic.io/vivadotcom/b02mhtnkg6WTq9xF_vivacom-logo-white-1200x630.png
layout: provider
modified: '2026-10-27'
name: Viva.com
nav: Providers
network: true
overview: 'Viva.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Banking, Europe, and Company.


  Viva.com''s developer surface includes documentation, pricing, getting-started guide, engineering blog, support, and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viva-com/viva-com-2026-11-03T150106.png
security:
- kind: domain-security
  name: Viva.com Domain Security
  slug: viva-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viva-com
tags:
- Fintech
- Payments
- Banking
- Europe
- Company
website: https://viva.com/
---
