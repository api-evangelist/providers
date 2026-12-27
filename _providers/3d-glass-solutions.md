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
  href: https://artifacts.apis.io/3d-glass-solutions/security/3d-glass-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3d-glass-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.3dgsinc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.3dgsinc.com/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.3dgsinc.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.3dgsinc.com/supplier-terms-and-conditions
- group: operate
  title: ''
  type: ContactUs
  url: https://www.3dgsinc.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/3dgsinc
- group: commercial
  href: https://artifacts.apis.io/3d-glass-solutions/terms/3d-glass-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3d-glass-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3d-glass-solutions/privacy/3d-glass-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3d-glass-solutions-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: 3DGS is a glass-substrate semiconductor foundry whose only "design enablement" surface is an EDA process design kit handed off to the AWR software group — the site has no developer, API or documentation section at all, and every spec and .well-known discovery path on 3dgsinc.com returns the Squarespace 404.
  evidence:
  - status: 404
    url: https://3dgsinc.com/openapi.json
  - status: 404
    url: https://3dgsinc.com/.well-known/api-catalog
  - status: 404
    url: https://3dgsinc.com/.well-known/agent-card.json
  - status: 404
    url: https://3dgsinc.com/llms.txt
  - status: 200
    url: https://www.3dgsinc.com/process-design-kit
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 3D Glass Solutions (3DGS) is a US-based pure-play glass foundry in Albuquerque, New Mexico that manufactures photo-definable glass-ceramic substrates for advanced semiconductor packaging. Its patented APEX Glass material supports through-glass vias (TGV), high-density interconnect, integrated passive devices, RF substrates, micro-cavities and 3D heterogeneous integration for wireless communications, aerospace and defense, photonics, HPC/AI and sensor markets. The company sells wafer processing, custom fabrication and design-enablement services — including process design kits (PDKs) delivered through EDA partners such as the AWR software group — rather than software, and publishes no public API, SDK, developer portal or machine-readable specification.
image: http://static1.squarespace.com/static/65e8b2455ebce721208a3f82/t/66160e433996332e807c5c47/1712721475580/Final+1+%281%29.png?format=1500w
layout: provider
modified: '2026-08-05'
name: 3D Glass Solutions
nav: Providers
network: true
overview: '3D Glass Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Advanced Packaging, Glass Substrates, RF Components, and Photonics.


  3D Glass Solutions'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3d-glass-solutions/3d-glass-solutions-2026-08-07T160700.png
security:
- kind: domain-security
  name: 3D Glass Solutions Domain Security
  slug: 3d-glass-solutions-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 3d-glass-solutions
tags:
- Semiconductors
- Advanced Packaging
- Glass Substrates
- RF Components
- Photonics
- Manufacturing
- Hardware
- Company
website: https://www.3dgsinc.com/
---
