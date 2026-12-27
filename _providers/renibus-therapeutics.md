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
- group: company
  title: ''
  type: Website
  url: https://www.renibus.com/
- group: company
  title: ''
  type: About
  url: https://www.renibus.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.renibus.com/news-and-events/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.renibus.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.renibus.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renibus.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renibus.com/terms-and-conditions/
- group: company
  title: ''
  type: Careers
  url: https://www.renibus.com/careers/
- group: auth
  href: https://artifacts.apis.io/renibus-therapeutics/security/renibus-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renibus-therapeutics-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/renibus-therapeutics_stock/
coverage:
  checked: '2026-08-05'
  detail: Rénibus is a clinical-stage drug developer whose entire public web presence is a ten-page WordPress/Avada marketing site (about, approach, patients, news, careers, contact, policies) with no developer, docs, or API section; api./developer./docs./portal.renibus.com do not resolve in DNS and every contract-discovery path returns 404 — the only machine-readable endpoint on the host is the generic WordPress /wp-json/ CMS route, which is not a product API.
  evidence:
  - status: 404
    url: https://www.renibus.com/openapi.json
  - status: 404
    url: https://www.renibus.com/.well-known/agent-card.json
  - status: 404
    url: https://www.renibus.com/.well-known/security.txt
  - status: 404
    url: https://www.renibus.com/llms.txt
  - status: 200
    url: https://www.renibus.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Rénibus Therapeutics is a privately held clinical-stage biopharmaceutical company headquartered in Southlake, Texas, developing treatments for cardio, renal and metabolic disease. Its pipeline is led by veverimer, a non-absorbed polymer in Phase 3 for metabolic acidosis in chronic kidney disease, and RBT-1 (stannic protoporfin / iron sucrose), a first-in-class intravenous pharmacologic preconditioning agent given 24-48 hours before non-emergent cardiac surgery to reduce post-operative complications, which holds FDA Breakthrough Therapy and Fast Track designations and completed the pivotal Phase 3 PROTECT trial. The company publishes a corporate marketing site, a news and events feed, an expanded access policy and patient information, but operates no developer program, public API, or machine-readable API contract.
image: https://www.renibus.com/wp-content/uploads/2022/10/renibus-therapeutics-logo-retina.png
layout: provider
modified: '2026-08-05'
name: Rénibus Therapeutics
nav: Providers
network: true
overview: 'Rénibus Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Pharmaceuticals, Life Sciences, and Healthcare.


  Rénibus Therapeutics'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/renibus-therapeutics/renibus-therapeutics-2026-09-02T153406.png
security:
- kind: domain-security
  name: Rénibus Therapeutics Domain Security
  slug: renibus-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: renibus-therapeutics
tags:
- Company
- Biopharmaceutical
- Pharmaceuticals
- Life Sciences
- Healthcare
- Clinical Trials
- Nephrology
- Cardiovascular
website: https://www.renibus.com/
---
