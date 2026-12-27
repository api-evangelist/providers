---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Heetch provides APIs for driver onboarding, trip management, payments, and fleet operations.
  name: Heetch API
  slug: heetch-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/heetch/authentication/heetch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heetch-authentication.yml
- group: other
  href: https://artifacts.apis.io/heetch/hosts/heetch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heetch-hosts.yml
- group: other
  href: https://artifacts.apis.io/heetch/vendors/heetch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heetch-vendors.yml
- group: start
  href: https://signup.heetch.com/driver
  title: ''
  type: SignUp
  url: https://signup.heetch.com/driver?utm_source=homepage&utm_medium=direct_traffic
- group: auth
  title: ''
  type: Security
  url: https://www.heetch.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.heetch.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heetch
- group: auth
  href: https://artifacts.apis.io/heetch/security/heetch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heetch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heetch/security/heetch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heetch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heetch.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heetch.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heetch.com/en/cgu
- group: company
  title: ''
  type: Blog
  url: https://www.heetch.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://support.heetch.com/fr/fr
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.heetch.com/openapi.json
  - status: 404
    url: https://docs.heetch.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Heetch is a French ride‑hailing platform founded in 2013, offering on‑demand transportation services across multiple European markets. It connects passengers with professional drivers through a mobile app, emphasizing low commissions, 24/7 availability, and a focus on safety and reliability. The company provides APIs for driver onboarding, trip management, payments, and fleet operations, enabling partners to integrate Heetch services into their own applications and platforms.
image: https://cdn.prod.website-files.com/6636379af570fb530071c9fc/663a2532b351d12286012617_Language.jpg
layout: provider
modified: '2026-12-03'
name: Heetch
nav: Providers
network: true
overview: 'Heetch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ride Hailing, Transportation, Europe, and Mobile.


  Heetch''s developer surface includes authentication, signup flow, getting-started guide, documentation, engineering blog, support, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heetch/heetch-2026-12-08T214149.png
security:
- kind: authentication
  name: Heetch Authentication
  slug: heetch-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Heetch Domain Security
  slug: heetch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Heetch Vulnerability Disclosure
  slug: heetch-vulnerability-disclosure
  summary_line: no policy recorded
slug: heetch
tags:
- Ride Hailing
- Transportation
- Europe
- Mobile
website: https://www.heetch.com
---
