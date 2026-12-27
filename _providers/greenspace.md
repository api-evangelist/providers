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
- description: Greenspace does not expose a public API. The company provides hydroponic farming services and its website offers information only.
  name: Greenspace API
  slug: greenspace-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/greenspace/hosts/greenspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenspace-hosts.yml
- group: other
  href: https://artifacts.apis.io/greenspace/vendors/greenspace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenspace-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greenspace.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://greenspace.com/media
- group: other
  title: ''
  type: Leadership
  url: https://greenspace.com/team
- group: company
  title: ''
  type: Blog
  url: https://greenspace.com/blog
- group: auth
  href: https://artifacts.apis.io/greenspace/security/greenspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenspace.com
coverage:
  checked: '2026-12-02'
  detail: Greenspace provides no public API and its website contains only product information.
  evidence:
  - status: 0
    url: https://api.greenspace.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Greenspace builds hyper‑local, hydroponic urban farms that deliver fresh, pesticide‑free produce year‑round to corporate offices, hotels, restaurants and community spaces. By converting under‑utilised city spaces into macro‑ and micro‑farms, Greenspace shortens supply chains to under 2 km, reduces water use by up to 95 % and provides measurable ESG impact aligned with UN Sustainable Development Goals. The company operates in Australian cities and offers B2B partnerships for sustainable food sourcing, aiming to transform urban food systems with traceable, resilient, and climate‑positive agriculture.
image: https://greenspace.com/hubfs/greenspace/images/find-your-farm-hero.jpg
layout: provider
modified: '2026-12-02'
name: Greenspace
nav: Providers
network: true
overview: 'Greenspace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Sustainability, Urban Farming, and Food Tech.


  Greenspace''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenspace/greenspace-2026-12-08T213250.png
security:
- kind: domain-security
  name: Greenspace Domain Security
  slug: greenspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greenspace
tags:
- Company
- Agriculture
- Sustainability
- Urban Farming
- Food Tech
- B2B
website: https://greenspace.com
---
