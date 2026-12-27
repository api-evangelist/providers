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
- group: auth
  href: https://artifacts.apis.io/oxa/security/oxa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oxa.tech/
- group: company
  title: ''
  type: About
  url: https://oxa.tech/about/
- group: other
  title: ''
  type: Products
  url: https://oxa.tech/products/
- group: company
  title: ''
  type: Blog
  url: https://oxa.tech/news-and-insights/
- group: operate
  title: ''
  type: Contact
  url: https://oxa.tech/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oxa.tech/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxa.tech/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oxauniversalautonomy
- group: company
  title: ''
  type: Careers
  url: https://oxa.tech/careers/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/oxa_stock/
- group: agent
  href: https://artifacts.apis.io/oxa/llms/oxa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxa-llms.txt
- group: other
  href: https://artifacts.apis.io/oxa/privacy/oxa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxa-privacy-policy.yml
coverage:
  checked: '2026-08-04'
  detail: Oxa's products and technology pages both advertise that Oxa Hub ships "an API for optional integration with existing logistics systems", but there is no developer portal, no reference and no spec anywhere public — every developer path on oxa.tech 404s, not one developer subdomain resolves, and the only route to the API is the Sales option on the contact form.
  evidence:
  - status: 200
    url: https://oxa.tech/products/
  - status: 404
    url: https://oxa.tech/developers
  - status: 404
    url: https://oxa.tech/openapi.json
  - status: 404
    url: https://oxa.tech/.well-known/agent-card.json
  - status: 200
    url: https://oxa.tech/contact/
  reason: sales-gate
  state: gated
created: '2026-08-04'
description: Oxa (formerly Oxbotica, rebranded in 2023) is a British autonomous vehicle software company founded in 2014 in Oxford, England by Paul Newman and Ingmar Posner. Oxa builds what it calls Universal Autonomy — self-driving software configurable for almost any vehicle in almost any environment — and sells it as Industrial Mobility Automation for ports, airports, manufacturing yards, solar farms and shuttle networks. Its product line is Oxa Driver (the autonomy stack), Oxa Foundry (a generative-AI training and assurance toolchain, previously marketed as Oxa MetaDriver), Reference Autonomy Designs (modular hardware integration blueprints), and Oxa Hub (a cloud fleet-management suite covering remote assist, task design, workspace mapping, digital twins and in-use monitoring). Oxa Hub is described on the marketing site as offering "an API for optional integration with existing logistics systems", but Oxa publishes no developer portal, no API reference and no machine-readable specification
  on any public host. The company raised a $115M Series C in 2023 with participation from Google, and works with Ocado Group, ZF and bp.
image: https://oxa.tech/_nuxt/image/012618.jpg
layout: provider
modified: '2026-08-04'
name: Oxa
nav: Providers
network: true
overview: 'Oxa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Automotive, Robotics, and Artificial Intelligence.


  Oxa''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oxa/oxa-2026-08-07T191159.png
security:
- kind: domain-security
  name: Oxa Domain Security
  slug: oxa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oxa
tags:
- Company
- Autonomous Vehicles
- Automotive
- Robotics
- Artificial Intelligence
- Fleet Management
- Logistics
- Transportation
- Industrial Automation
- United Kingdom
website: https://oxa.tech/
---
