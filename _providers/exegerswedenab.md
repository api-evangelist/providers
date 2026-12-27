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
- group: build
  href: https://artifacts.apis.io/exegerswedenab/packages/exegerswedenab-packages.yml
  title: ''
  type: SDKs
  url: packages/exegerswedenab-packages.yml
- group: build
  href: https://artifacts.apis.io/exegerswedenab/packages/exegerswedenab-packages.yml
  title: ''
  type: Packages
  url: packages/exegerswedenab-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exeger.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.exeger.com/news/meet-exeger-at-ces/
- group: start
  title: ''
  type: Login
  url: https://www.exeger.com/sign-in/
- group: other
  title: ''
  type: Leadership
  url: https://www.exeger.com/about-us/management/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Exeger
- group: other
  href: https://artifacts.apis.io/exegerswedenab/hosts/exegerswedenab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exegerswedenab-hosts.yml
- group: auth
  href: https://artifacts.apis.io/exegerswedenab/security/exegerswedenab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exegerswedenab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exeger.com/
coverage:
  checked: '2026-12-21'
  detail: OpenAPI spec endpoint https://api.exeger.com/openapi.json returned no content
  evidence:
  - status: null
    url: https://api.exeger.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Exegerswedenab is a Swedish technology company that provides API-driven services for data integration and workflow automation. The company focuses on enabling enterprises to connect disparate systems, automate business processes, and expose internal functionalities through secure, well-documented APIs. Their platform supports RESTful endpoints, webhook notifications, and SDKs for multiple programming languages, aiming to streamline digital transformation initiatives for clients across various industries.
image: https://www.exeger.com/uploads/2023/12/DSC01883_test-scaled.jpg
layout: provider
modified: '2026-12-01'
name: Exegerswedenab
nav: Providers
network: true
overview: Exegerswedenab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar Cells, Smart Home, Smart Retail, Manufacturing, and Sustainable Products.
random_paper: 1
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exegerswedenab Domain Security
  slug: exegerswedenab-domain-security
  summary_line: TLSv1.3 · DMARC
slug: exegerswedenab
tags:
- Solar Cells
- Smart Home
- Smart Retail
- Manufacturing
- Sustainable Products
website: https://www.exeger.com/
---
