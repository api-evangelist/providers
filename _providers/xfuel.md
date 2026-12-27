---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/xfuel/security/xfuel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xfuel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xfuel.com
- group: agent
  href: https://artifacts.apis.io/xfuel/llms/xfuel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xfuel-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://xfuel.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://xfuel.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xfuel.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://xfuel.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://xfuel.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/xfuelhq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/xfuelhq
- group: other
  href: https://artifacts.apis.io/xfuel/privacy/xfuel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xfuel-privacy-policy.yml
created: '2026-07-17'
description: XFuel develops, patents, and deploys technologies that transform diverse waste into low-carbon drop-in transport fuels, using its Chemical Liquid Refining (CLR) and Mechanical Carbon Conversion (MECC) processes to produce marine (ISO 8217 DMA), road (EN590), and in-development sustainable aviation fuels. Headquartered in Dublin, Ireland, with operations in Bunyola, Spain, and backed by Union Square Ventures. XFuel publishes no public API or developer program as of 2026-07-21.
image: https://xfuel.com/wp-content/uploads/2026/01/cropped-xfuel-ico-c-192x192.png
layout: provider
modified: '2026-07-21'
name: XFuel
nav: Providers
network: true
overview: 'XFuel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Biofuels, Sustainability, and Transportation.


  XFuel''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xfuel/xfuel-2026-09-02T171126.png
security:
- kind: domain-security
  name: XFuel Domain Security
  slug: xfuel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xfuel
tags:
- Company
- Energy
- Biofuels
- Sustainability
- Transportation
- Climate
- Waste-to-Fuel
website: https://xfuel.com
---
