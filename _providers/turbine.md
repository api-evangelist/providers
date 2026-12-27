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
  type: BlogRSS
  url: https://blog.turbine.ai/feed
- group: company
  title: ''
  type: Website
  url: https://turbine.ai/
- group: company
  title: ''
  type: Blog
  url: https://turbine.ai/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turbine.ai/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/turbine-ai
- group: auth
  href: https://artifacts.apis.io/turbine/security/turbine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbine-domain-security.yml
created: '2026-07-17'
description: Turbine (Turbine Ltd) is a Budapest-based AI biotechnology company that virtualizes biological experiments to accelerate and de-risk drug discovery. Its Simulated Cell platform trains virtual cells on genomic, transcriptomic, and perturbation-response data, then runs millions of in silico experiments per day to predict therapy response across cell lines, patient-derived organoids and xenografts, and patient samples. Turbine offers partner-facing products for target discovery and de-risking, combination design, and ADC (antibody-drug conjugate) intelligence, and works with pharmaceutical partners including AstraZeneca and MSD. The company publishes research code and benchmarks on GitHub but exposes no public developer API; this profile captures its identity, security posture, and web properties for the API Evangelist network.
image: https://turbine.ai/wp-content/uploads/2024/12/cropped-cropped-favicon-192x192.png
layout: provider
modified: '2026-10-06'
name: Turbine
nav: Providers
network: true
overview: 'Turbine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Drug Discovery, and Artificial Intelligence.


  Turbine''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.46
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turbine/turbine-2026-09-02T164528.png
security:
- kind: domain-security
  name: Turbine Domain Security
  slug: turbine-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: turbine
tags:
- Company
- Healthcare
- Biotechnology
- Drug Discovery
- Artificial Intelligence
- Life Sciences
- Simulation
website: https://turbine.ai/
---
