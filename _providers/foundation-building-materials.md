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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.myfbm.com/
- group: auth
  href: https://artifacts.apis.io/foundation-building-materials/security/foundation-building-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundation-building-materials-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.myfbm.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.myfbm.com
- group: company
  title: ''
  type: Blog
  url: https://www.myfbm.com/news
- group: operate
  title: ''
  type: FAQ
  url: https://www.myfbm.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.myfbm.com/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.myfbm.com/feedback
- group: start
  title: ''
  type: Login
  url: https://www.myfbm.com/login
- group: start
  title: ''
  type: Signup
  url: https://www.myfbm.com/register
- group: start
  title: ''
  type: GettingStarted
  url: https://www.myfbm.com/track-guest-order
- group: company
  title: ''
  type: Careers
  url: https://www.myfbm.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foundation-building-materials/
- group: other
  title: ''
  type: X
  url: https://twitter.com/myfbmnow
- group: auth
  title: ''
  type: Compliance
  url: https://www.myfbm.com/prop-65
created: '2026-05-05'
description: Foundation Building Materials (FBM) is a leading North American distributor of interior building products — drywall, steel framing, acoustic ceilings, insulation, and complementary construction supplies — serving commercial and residential contractors across the United States and Canada. Headquartered in Santa Ana, California, FBM operates a national branch network and a unified customer ordering platform at myfbm.com (consolidating the legacy fbmsales.com, MyRIS, and MyFBM portals) along with iOS/Android mobile apps for contractors. In April 2025, FBM acquired KCG/Rew Materials, adding 800 employees and 45 distribution branches across 23 states. In August 2025, Lowe's announced an agreement to acquire FBM. Brand families operating under FBM include FBM, RIS, Pacific Source, and Unified Door. FBM does not currently expose any public developer APIs, OpenAPI documentation, partner integration program, SDK, or GitHub organization — its digital surface is limited to buyer-facing
  e-commerce (search, ordering, order tracking, quick-order PDF/photo ingestion via "Quick Order Entry") rather than a developer/integration product.
image: https://www.myfbm.com/favicon.ico
layout: provider
modified: '2026-05-23'
name: Foundation Building Materials
nav: Providers
network: true
overview: 'Foundation Building Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Building Materials, Distribution, Construction, Drywall, and Steel Framing.


  Foundation Building Materials'' developer surface includes developer portal, documentation, engineering blog, FAQ, support, signup flow, getting-started guide, and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundation-building-materials/foundation-building-materials-2026-06-20T181456.png
security:
- kind: domain-security
  name: Foundation Building Materials Domain Security
  slug: foundation-building-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foundation-building-materials
tags:
- Building Materials
- Distribution
- Construction
- Drywall
- Steel Framing
- Acoustic Ceilings
- Insulation
- Wholesale
- B2B Commerce
- Contractor Supply
- North America
website: https://www.myfbm.com/
---
