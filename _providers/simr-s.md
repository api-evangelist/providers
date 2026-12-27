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
  href: https://artifacts.apis.io/simr-s/security/simr-s-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simr-s-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.simr.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.simr.com
- group: company
  title: ''
  type: About
  url: https://www.simr.com/about
- group: other
  title: ''
  type: Product
  url: https://www.simr.com/product
- group: company
  title: ''
  type: Blog
  url: https://blog.simr.com/
- group: operate
  title: ''
  type: Support
  url: https://www.simr.com/support
- group: operate
  title: ''
  type: Contact
  url: https://www.simr.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simr.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sim-r/
- group: other
  href: https://artifacts.apis.io/simr-s/privacy/simr-s-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simr-s-privacy-policy.yml
created: '2026-07-17'
description: Simr (a registered trademark of The UberCloud, Inc., based in Los Altos, California) is a Simulation Operations Automation (SimOps) platform that streamlines complex engineering simulations across the product-development lifecycle. It provides self-service, automated infrastructure for running CFD, FEA, multi-physics, and system-level simulations with major solvers such as ANSYS, Abaqus, and COMSOL, deploying directly into customer-owned cloud environments on AWS, Azure, and Google Cloud, or on-premises. Simr targets enterprise manufacturers, reducing operational overhead for engineering teams while keeping data control and compliance security-first. It was surfaced as a portfolio company of Earlybird and profiled in the API Evangelist network; as of this pass Simr publishes no public API, developer portal, SDK, or machine-readable API surface.
image: https://www.simr.com/hubfs/SIMR_Logo_FNL0324_RGB.svg
layout: provider
modified: '2026-10-06'
name: Simr
nav: Providers
network: true
overview: 'Simr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Simulation, Sim Ops, Simulation Operations, and HPC.


  Simr''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 6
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
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simr-s/simr-s-2026-09-02T155601.png
security:
- kind: domain-security
  name: Simr Domain Security
  slug: simr-s-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simr-s
tags:
- Company
- Simulation
- Sim Ops
- Simulation Operations
- HPC
- CAE
- Engineering
- Cloud
website: https://www.simr.com
---
