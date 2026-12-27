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
api_count: 1
apis:
- description: API reference documentation for FlexCompute's simulation products, listed on the documentation site.
  name: FlexCompute API
  slug: flexcompute-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://flexcompute.com/about/security
- group: design
  href: https://artifacts.apis.io/flexcompute/conformance/flexcompute-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexcompute-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexcompute/llms/flexcompute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexcompute-llms.txt
- group: other
  href: https://artifacts.apis.io/flexcompute/hosts/flexcompute-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexcompute-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexcompute/vendors/flexcompute-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexcompute-vendors.yml
- group: build
  href: https://artifacts.apis.io/flexcompute/packages/flexcompute-packages.yml
  title: ''
  type: SDKs
  url: packages/flexcompute-packages.yml
- group: build
  href: https://artifacts.apis.io/flexcompute/packages/flexcompute-packages.yml
  title: ''
  type: Packages
  url: packages/flexcompute-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://flexcompute.com/about/security
- group: company
  title: ''
  type: Newsroom
  url: https://flexcompute.com/news
- group: start
  title: ''
  type: Login
  url: https://flexcompute.com/signin
- group: other
  title: ''
  type: Leadership
  url: https://flexcompute.com/about/team
- group: auth
  href: https://artifacts.apis.io/flexcompute/security/flexcompute-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flexcompute-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flexcompute/security/flexcompute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexcompute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexcompute.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flexcompute.com/support/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://flexcompute.com/support/documentation
- group: company
  title: ''
  type: Blog
  url: https://flexcompute.com/blog
- group: operate
  title: ''
  type: Support
  url: https://flexcompute.com/support/technical-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexcompute.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexcompute.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://flexcompute.com/about/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flexcompute-inc/
- group: other
  title: ''
  type: X
  url: https://x.com/FlexcomputeX
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@flexcompute
coverage:
  checked: '2026-12-01'
  detail: Documentation site renders API reference via JavaScript, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://flexcompute.com/support/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: FlexCompute, founded by engineers from MIT and Stanford, redefines simulation technology to accelerate hardware development. Their platform offers GPU‑native physics twins, simulation tools like Tidy3D, PhotonForge, RF Flow, GeometryAI, and AutoInsight, enabling faster innovation, cost reduction, and risk mitigation across industries.
image: https://cdn.prod.website-files.com/6aa3fedc98313207b0a80fe1/6ae0f20629349ab6e1968a3a_og-flexcompute-1200x630.png
layout: provider
modified: '2026-12-01'
name: FlexCompute
nav: Providers
network: true
overview: 'FlexCompute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Simulation, GPU Computing, Physics, AI Automation, and Computational Fluid Dynamics.


  FlexCompute''s developer surface includes documentation, API reference, engineering blog, support, YouTube channel, and 19 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 24.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FlexCompute Domain Security
  slug: flexcompute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FlexCompute Trust Center
  slug: flexcompute-trust-center
  summary_line: SOC 2, ISO 27001
slug: flexcompute
tags:
- Simulation
- GPU Computing
- Physics
- AI Automation
- Computational Fluid Dynamics
- Photonics
- Aerospace
website: https://flexcompute.com/
---
