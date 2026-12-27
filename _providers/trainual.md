---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/trainual/plans/trainual-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trainual-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trainual.com/
- group: auth
  href: https://artifacts.apis.io/trainual/authentication/trainual-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trainual-authentication.yml
- group: agent
  href: https://artifacts.apis.io/trainual/llms/trainual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trainual-llms.txt
- group: agent
  href: https://artifacts.apis.io/trainual/well-known/trainual-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trainual-well-known.yml
- group: other
  href: https://artifacts.apis.io/trainual/hosts/trainual-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trainual-hosts.yml
- group: other
  href: https://artifacts.apis.io/trainual/vendors/trainual-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trainual-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trainual.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.trainual.com/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trainual.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trainual.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trainual.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://trainual.com/news
- group: other
  title: ''
  type: Leadership
  url: https://trainual.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://help.trainual.com/en/okta-sso-setup-guide
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.trainual.com`
- group: docs
  title: ''
  type: APIReference
  url: https://developers.trainual.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trainual
- group: auth
  href: https://artifacts.apis.io/trainual/security/trainual-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trainual-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trainual/security/trainual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trainual.com/
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine-readable spec was found; attempts to fetch common OpenAPI URLs returned 404.
  evidence:
  - status: 404
    url: https://api.trainual.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Trainual provides a comprehensive training, operations, and performance software platform that helps businesses standardize processes, onboard employees, set goals, track performance, and manage knowledge. The solution includes AI assistance, customizable training modules, and tools for documentation, meeting management, and workflow automation, serving teams of all sizes across various industries.
image: https://cdn.prod.website-files.com/699d952b0db70396d7a1210a/69a0139f7a52ce532c06a55e_trainual-og-image.avif
layout: provider
modified: '2026-12-23'
name: Trainual
nav: Providers
network: true
overview: 'Trainual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Training, Performance, Artificial Intelligence, and Documentation.


  Trainual''s developer surface includes authentication, support, pricing, getting-started guide, API reference, and 16 more developer resources.'
plans:
- name: Trainual Plans Pricing
  plan_count: 1
  slug: trainual-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trainual Authentication
  slug: trainual-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trainual Domain Security
  slug: trainual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trainual Trust Center
  slug: trainual-trust-center
  summary_line: SOC 2, GDPR
slug: trainual
tags:
- Training
- Performance
- Artificial Intelligence
- Documentation
website: https://trainual.com/
---
