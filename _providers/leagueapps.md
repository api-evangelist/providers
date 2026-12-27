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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for LeagueApps platform, documented on the Getting Started page.
  name: LeagueApps API
  slug: leagueapps-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/leagueapps/vendors/leagueapps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leagueapps-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://leagueapps.com/security-policy/
- group: agent
  href: https://artifacts.apis.io/leagueapps/well-known/leagueapps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leagueapps-well-known.yml
- group: other
  href: https://artifacts.apis.io/leagueapps/hosts/leagueapps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leagueapps-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leagueapps.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.leagueapps.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leagueapps.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://leagueapps.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://leagueapps.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeagueApps
- group: auth
  href: https://artifacts.apis.io/leagueapps/security/leagueapps-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leagueapps-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leagueapps/security/leagueapps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leagueapps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leagueapps.com/
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.leagueapps.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: LeagueApps provides a comprehensive youth sports management platform that helps organizations streamline registration, payments, communications, scheduling, reporting, and facility management. The solution includes mobile apps, customizable websites, and integration capabilities, enabling sports clubs, leagues, and camps to efficiently run their operations and engage participants.
image: https://leagueapps.com/wp-content/uploads/2020/10/LeagueApps-Logo-Green_gradient.png
layout: provider
modified: '2026-12-05'
name: LeagueApps
nav: Providers
network: true
overview: 'LeagueApps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Youth Sports, Management Platform, Registration, Payments, and Scheduling.


  LeagueApps'' developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 15.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leagueapps/leagueapps-2026-12-08T224155.png
security:
- kind: domain-security
  name: LeagueApps Domain Security
  slug: leagueapps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LeagueApps Trust Center
  slug: leagueapps-trust-center
  summary_line: SOC 2, PCI DSS
slug: leagueapps
tags:
- Youth Sports
- Management Platform
- Registration
- Payments
- Scheduling
website: https://leagueapps.com/
---
