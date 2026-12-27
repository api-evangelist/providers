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
  href: https://artifacts.apis.io/aviceda-therapeutics/security/aviceda-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviceda-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avicedarx.com/
- group: company
  title: ''
  type: About
  url: https://www.avicedarx.com/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.avicedarx.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.avicedarx.com/careers
- group: company
  title: ''
  type: News
  url: https://www.avicedarx.com/company-updates
- group: company
  title: ''
  type: Investors
  url: https://www.avicedarx.com/investors
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aviceda-therapeutics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/avicedarx
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/aviceda-therapeutics_stock/
coverage:
  checked: '2026-08-06'
  detail: Aviceda is a clinical-stage biotech developing the AVD-104 nanoparticle for geographic atrophy; its entire web presence is a ten-page corporate brochure at avicedarx.com (sitemap.xml lists only home, technology-platform, lead-asset, pipeline, publications, company-updates, about-us, investors, careers, contact) with no developer section, and api./developer./docs.avicedarx.com do not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.avicedarx.com/sitemap.xml
  - status: 404
    url: https://www.avicedarx.com/openapi.json
  - status: 404
    url: https://www.avicedarx.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Aviceda Therapeutics is a private, late-stage clinical biotechnology company based in Cambridge, Massachusetts that describes itself as the world leader in glyco-immune checkpoint therapeutics. It develops immune-mediated therapies built on a glyco-mimetic nanoparticle platform that targets the interaction between sialic acids on cell surfaces and Siglec immune receptors in order to modulate aberrant inflammation. Its lead asset, AVD-104, is an intravitreally administered sialic-acid-coated nanoparticle being evaluated in the Phase 2/3 SIGLEC trial for geographic atrophy secondary to age-related macular degeneration. Aviceda is a therapeutics developer, not a software vendor: it publishes no developer program, no public API, and no machine-readable API artifacts.'
image: https://www.avicedarx.com/media/logo/aviceda.svg
layout: provider
modified: '2026-08-06'
name: Aviceda Therapeutics
nav: Providers
network: true
overview: 'Aviceda Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Therapeutics, and Ophthalmology.


  Aviceda Therapeutics'' developer surface includes product news and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aviceda-therapeutics/aviceda-therapeutics-2026-08-07T162022.png
security:
- kind: domain-security
  name: Aviceda Therapeutics Domain Security
  slug: aviceda-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: aviceda-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Therapeutics
- Ophthalmology
- Clinical Trials
- Life Sciences
website: https://www.avicedarx.com/
---
