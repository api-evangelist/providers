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
  href: https://artifacts.apis.io/pillar/security/pillar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pillar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pillar.it
- group: operate
  title: ''
  type: Support
  url: https://aiuto.pillar.it
- group: company
  title: ''
  type: Blog
  url: https://pillar.it/risorse/blog
- group: start
  title: ''
  type: SignUp
  url: https://pillar.it/prenota-demo
- group: start
  title: ''
  type: Login
  url: https://app.pillar.it
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pillar.it/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pillar.it/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/pillar/terms/pillar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pillar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pillar/privacy/pillar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pillar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pillar/eligibility/pillar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pillar-eligibility.yml
created: '2026-07-17'
description: Pillar is an Italian construction-technology company, founded in 2025 and headquartered in Milan, building what it calls the operating system for the construction industry (il sistema operativo per l'edilizia). Its cloud platform unifies the back office of building firms (imprese edili) — invoicing (fatturazione), cash-flow management (flussi di cassa), bank reconciliation, quotes and estimates (preventivi), procurement, job and project cost control (gestione commessa), and delivery notes and site work reports (DDT e rapportini) — alongside on-site safety (Pillar Sicurezza) and an AI layer (Pillar AI) that automates data entry in real time, including inputs captured from the job site over WhatsApp. Pillar is backed by Earlybird Venture Capital and today reaches customers through a book-a-demo model rather than a public self-serve signup or a developer-facing API; no public API, SDK, or developer documentation surface was found during enrichment.
image: https://pillar.it/og/og-it.png
layout: provider
modified: '2026-07-20'
name: Pillar
nav: Providers
network: true
overview: 'Pillar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Vertical SaaS, and Invoicing.


  Pillar''s developer surface includes support, engineering blog, signup flow, and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 13.7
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
screenshot: https://apis.io/screenshots/pillar/pillar-2026-09-02T151248.png
security:
- kind: domain-security
  name: Pillar Domain Security
  slug: pillar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pillar
tags:
- Company
- Construction
- Construction Technology
- Vertical SaaS
- Invoicing
- Cash Flow Management
- Procurement
- Project Management
- Field Management
- Artificial Intelligence
- Italy
website: https://pillar.it
---
