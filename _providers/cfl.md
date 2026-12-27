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
  href: https://artifacts.apis.io/cfl/hosts/cfl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cfl-hosts.yml
- group: other
  href: https://artifacts.apis.io/cfl/vendors/cfl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cfl-vendors.yml
- group: build
  href: https://artifacts.apis.io/cfl/packages/cfl-packages.yml
  title: ''
  type: SDKs
  url: packages/cfl-packages.yml
- group: build
  href: https://artifacts.apis.io/cfl/packages/cfl-packages.yml
  title: ''
  type: Packages
  url: packages/cfl-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cfl.ca/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cfl.ca/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cfl.ca/categories/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cfl
- group: auth
  href: https://artifacts.apis.io/cfl/security/cfl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cfl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cfl.ca/
- group: commercial
  href: https://artifacts.apis.io/cfl/terms/cfl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cfl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cfl/privacy/cfl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cfl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cfl/eligibility/cfl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cfl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cfl/ai-preferences/cfl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cfl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cfl/data-license/cfl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cfl-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The CFL website provides no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API specifications.
  evidence:
  - status: 404
    url: https://cfl.ca/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: The Canadian Football League (CFL) provides professional football in Canada, offering a comprehensive online presence that includes game schedules, live scores, team statistics, news articles, ticket sales, and a fan shop. The official website cfl.ca serves as the central hub for fans to access standings, watch highlights, and engage with league content across English and French languages.
image: https://images.ctfassets.net/yfsr4emgn242/6irHSoTcN8dtCf4kNcZxWp/4cb3324da1b65baee6f103b5e74c69ad/6ed59a5de5a1bb9146f0611ff460986221ae2534.jpg?w=1200&h=630&fit=fill
layout: provider
modified: '2026-10-28'
name: CFL scoreboard JSON
nav: Providers
network: true
overview: CFL scoreboard JSON is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Football, Canada, Professional League, and Entertainment.
random_paper: 29
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cfl/cfl-2026-11-03T123756.png
security:
- kind: domain-security
  name: CFL scoreboard JSON Domain Security
  slug: cfl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cfl
tags:
- Sports
- Football
- Canada
- Professional League
- Entertainment
website: https://cfl.ca/
---
