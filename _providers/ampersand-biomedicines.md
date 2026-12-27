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
  href: https://artifacts.apis.io/ampersand-biomedicines/security/ampersand-biomedicines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampersand-biomedicines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ampersand.bio/
- group: company
  title: ''
  type: Blog
  url: https://www.ampersand.bio/news
- group: operate
  title: ''
  type: Contact
  url: https://www.ampersand.bio/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ampersand.bio/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.ampersand.bio/cookie-policy
- group: company
  title: ''
  type: Careers
  url: https://www.ampersand.bio/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ampersand-biomedicines
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AmpersandBio
- group: company
  title: ''
  type: Investor
  url: https://www.flagshippioneering.com/companies/ampersand-biomedicines
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/ampersand-biomedicines_stock/
- group: other
  href: https://artifacts.apis.io/ampersand-biomedicines/privacy/ampersand-biomedicines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ampersand-biomedicines-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Ampersand Biomedicines is a preclinical therapeutics developer whose AND Platform is internal drug-discovery tooling, not a product — the corporate site at ampersand.bio has only Science, Pipeline, Team, News, Careers and Contact sections, no api/docs/developer subdomain resolves in DNS, and every contract-discovery path returned 404.
  evidence:
  - status: 200
    url: https://www.ampersand.bio/
  - status: 404
    url: https://www.ampersand.bio/openapi.json
  - status: 404
    url: https://www.ampersand.bio/llms.txt
  - status: 404
    url: https://www.ampersand.bio/.well-known/agent-card.json
  - status: 404
    url: https://www.ampersand.bio/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Ampersand Biomedicines is a Boston-based biotechnology company founded in 2020 out of Flagship Pioneering that designs programmable biologic medicines intended to act only at the site of disease. Its computationally powered Address, Navigate, Determine (AND) Platform pairs a multi-omics "Address Map" of healthy and diseased human tissue with high-throughput microfluidic binder generation and AI-guided binder prediction to design AND-Body therapeutics, which combine a localizing element with an actuator so activity is conditional on the target tissue. The company raised a $65M Series B in March 2025 from Flagship Pioneering and Eli Lilly, and partners with Pioneering Medicines and Pfizer. It is a preclinical therapeutics developer, not a software vendor: the computational platform is internal tooling for its own drug discovery and is not offered to third parties, and the company publishes no public API, developer portal, SDK, or machine-readable specification.'
image: https://cdn.prod.website-files.com/62e1567a532ab570f765e32c/63beca5200a95d31d65346ad_Ampersand-logo-color.svg
layout: provider
modified: '2026-08-06'
name: Ampersand Biomedicines
nav: Providers
network: true
overview: 'Ampersand Biomedicines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Drug Discovery, and Life Sciences.


  Ampersand Biomedicines'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ampersand-biomedicines/ampersand-biomedicines-2026-08-07T161340.png
security:
- kind: domain-security
  name: Ampersand Biomedicines Domain Security
  slug: ampersand-biomedicines-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ampersand-biomedicines
tags:
- Company
- Biotechnology
- Therapeutics
- Drug Discovery
- Life Sciences
- Computational Biology
- Precision Medicine
- Flagship Pioneering
website: https://www.ampersand.bio/
---
