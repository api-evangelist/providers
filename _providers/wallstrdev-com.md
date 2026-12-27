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
- description: API documentation for WallstrDev services.
  name: WallstrDev Documentation API
  slug: wallstrdev-documentation-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/wallstrdev-com/llms/wallstrdev-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallstrdev-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wallstrdev-com/hosts/wallstrdev-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wallstrdev-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wallstrdev.com/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://wallstrdev.com/status/
- group: auth
  title: ''
  type: Security
  url: https://wallstrdev.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wallstrdev.com/de/datenschutz-smartmatch/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pkhaninejad
- group: docs
  title: ''
  type: Documentation
  url: https://wallstrdev.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://wallstrdev.com/blog/
- group: auth
  href: https://artifacts.apis.io/wallstrdev-com/security/wallstrdev-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wallstrdev-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wallstrdev-com/security/wallstrdev-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallstrdev-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wallstrdev.com/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or gRPC contracts were found.
  evidence:
  - status: 200
    url: https://wallstrdev.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WallstrDev is a Berlin‑based cloud and AWS consulting firm offering senior‑level architecture, cost‑optimization, and software development services. With over 12 years of experience, they help fintech, marketplaces, and infrastructure teams ship production systems quickly, providing audits, blueprints, and hands‑on implementation across AWS, Azure, and GCP.
image: https://wallstrdev.com/wp-content/uploads/2026/05/screenshot-1-full-graph.png
layout: provider
modified: '2026-11-28'
name: WallstrDev
nav: Providers
network: true
overview: 'WallstrDev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Consulting, Amazon Web Services, Architecture, and Berlin.


  WallstrDev''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WallstrDev Domain Security
  slug: wallstrdev-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WallstrDev Vulnerability Disclosure
  slug: wallstrdev-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: wallstrdev-com
tags:
- Cloud
- Consulting
- Amazon Web Services
- Architecture
- Berlin
website: https://wallstrdev.com/
---
