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
  href: https://artifacts.apis.io/hades/security/hades-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hades-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hades.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hades.com/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://www.hades.com/imprint
- group: company
  title: ''
  type: Careers
  url: https://www.hades.com/hiring
- group: company
  title: ''
  type: Partners
  url: https://www.hades.com/partners
- group: company
  title: ''
  type: Press
  url: https://www.hades.com/press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hades/
- group: other
  title: ''
  type: X
  url: https://x.com/Hades
- group: other
  href: https://artifacts.apis.io/hades/privacy/hades-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hades-privacy-policy.yml
created: '2026-07-17'
description: Hades Mining GmbH is a Munich-based deep-tech extraction company building technology-first methods for accessing critical minerals and geothermal energy from ultra-deep rock formations. Its flagship system, Cerberus, uses high-power continuous-wave fiber lasers delivered through proprietary fiber optics to fracture rock without mechanical bit wear, paired with in-situ recovery (ISR) fluid circulation to extract minerals without open-pit excavation. The company positions itself at the intersection of geology, engineering, and geopolitics under the tagline "Sovereignty begins subsurface," aiming to reduce Western dependence on imported critical minerals. Hades is backed by HV Capital and Headline via a EUR 15M seed round. As a physical deep-tech extraction company, Hades publishes no public developer API, SDK, or MCP surface at this time.
image: https://cdn.prod.website-files.com/688b513c77411edaa4f0c322/68b55ec287f35d2c5ceb2cd6_ogimage-compressed.jpeg
layout: provider
modified: '2026-07-19'
name: Hades
nav: Providers
network: true
overview: 'Hades is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Mining, Critical Minerals, and Geothermal Energy.


  Hades'' developer surface includes legal docs and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.47
  coverage:
    artifact_dirs: 4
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hades/hades-2026-07-25T220524.png
security:
- kind: domain-security
  name: Hades Domain Security
  slug: hades-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hades
tags:
- Company
- Deep Tech
- Mining
- Critical Minerals
- Geothermal Energy
- Laser Drilling
- In-Situ Recovery
- Energy
- Germany
website: https://www.hades.com
---
