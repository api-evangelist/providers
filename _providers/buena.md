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
  href: https://artifacts.apis.io/buena/security/buena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buena.com/
- group: company
  title: ''
  type: Blog
  url: https://www.buena.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buena.com/datenschutz
- group: company
  title: ''
  type: Impressum
  url: https://www.buena.com/impressum
- group: company
  title: ''
  type: Careers
  url: https://www.buena.com/careers
- group: other
  href: https://artifacts.apis.io/buena/privacy/buena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buena-privacy-policy.yml
created: '2026-07-17'
description: Buena (Buena GmbH) is a Berlin-based modern property management company serving real estate owners across Germany, managing over 70,000 units. It provides WEG (condominium / Wohnungseigentümergemeinschaft) management, rental property management (Mietverwaltung), and property-management succession (Nachfolge) for owners seeking an alternative to conventional, reactive administrators. Buena positions itself as a technology-forward, proactive Hausverwaltung. It was surfaced as a portfolio company of EQT Ventures and GV and added to the API Evangelist network. As of this enrichment pass Buena publishes no public API, developer portal, SDK, or technical documentation — this profile captures verified company identity and public web properties only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buena.png
layout: provider
modified: '2026-07-18'
name: Buena
nav: Providers
network: true
overview: 'Buena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Housing, Property Management, Real Estate, and PropTech.


  Buena''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.05
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buena/buena-2026-07-25T204029.png
security:
- kind: domain-security
  name: Buena Domain Security
  slug: buena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buena
tags:
- Company
- Housing
- Property Management
- Real Estate
- PropTech
- Germany
- WEG Verwaltung
- Rental Management
website: https://www.buena.com/
---
