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
- group: other
  href: https://artifacts.apis.io/iktos/hosts/iktos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iktos-hosts.yml
- group: other
  href: https://artifacts.apis.io/iktos/vendors/iktos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iktos-vendors.yml
- group: build
  href: https://artifacts.apis.io/iktos/packages/iktos-packages.yml
  title: ''
  type: SDKs
  url: packages/iktos-packages.yml
- group: build
  href: https://artifacts.apis.io/iktos/packages/iktos-packages.yml
  title: ''
  type: Packages
  url: packages/iktos-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iktos.ai/legal/legal-notice-and-privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://iktos.ai/resources/press/blog-care
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iktos
- group: auth
  href: https://artifacts.apis.io/iktos/security/iktos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iktos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iktos.ai
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.iktos.ai/openapi.json
  - status: 404
    url: https://iktos.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Iktos is a biotech company leveraging generative AI and robotics to accelerate drug discovery. Based in Paris, France, Iktos offers platforms such as Makya for retrosynthesis, Spaya for discovery, and a robotics pipeline to streamline synthesis. Their mission is to deliver new treatments faster, improving global health outcomes through innovative AI-driven solutions.
layout: provider
modified: '2026-12-03'
name: Iktos
nav: Providers
network: true
overview: Iktos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Generative AI, Retrosynthesis, Robotics, Drug Discovery, and Pharmaceuticals.
random_paper: 34
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    base: 8.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Iktos Domain Security
  slug: iktos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iktos
tags:
- Generative AI
- Retrosynthesis
- Robotics
- Drug Discovery
- Pharmaceuticals
- Biotechnology
website: https://iktos.ai
---
