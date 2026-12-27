---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.flatlooker.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.manda.fr/ — a different registrable domain (flatlooker.com -> manda.fr), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/flatlooker/security/flatlooker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatlooker-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flatlooker/llms/flatlooker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flatlooker-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.flatlooker.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.manda.fr/tarifs
- group: company
  title: ''
  type: Blog
  url: https://www.manda.fr/ressources
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.manda.fr/hc/fr
- group: operate
  title: ''
  type: Support
  url: https://support.manda.fr/hc/fr
created: '2026-07-17'
description: Flatlooker (founded 2016) is a French digital real-estate agency for online rental search, tenant placement, and full rental property management (gestion locative). It now operates under the Manda brand (formerly Flatlooker and Hello Syndic); flatlooker.com redirects to manda.fr. Manda covers rental and property management, sales, condominium (syndic) management, and energy renovation for owners, tenants, investors, and co-ownerships across France, working primarily online — remote viewings, electronic dossiers and signatures, and mobile apps to track properties in real time — while relying on local agents in Paris, Lyon, and Marseille. Flatlooker was surfaced as a Partech portfolio company. It publishes no public developer API; this profile captures its live llms.txt and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flatlooker.png
layout: provider
modified: '2026-07-19'
name: Flatlooker
nav: Providers
network: true
overview: 'Flatlooker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Real Estate, Property Management, and Rentals.


  Flatlooker''s developer surface includes pricing, engineering blog, support, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flatlooker/flatlooker-2026-07-25T214724.png
security:
- kind: domain-security
  name: Flatlooker Domain Security
  slug: flatlooker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flatlooker
tags:
- Company
- Marketplace
- Real Estate
- Property Management
- Rentals
- PropTech
- France
website: https://www.flatlooker.com/
---
