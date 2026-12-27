---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kachink provides an MCP server for finance tracking, documented at the developer portal.
  name: Kachink MCP
  slug: mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kachink-app/plans/kachink-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kachink-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kachink-app/security/kachink-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kachink-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kachink-app/well-known/kachink-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kachink-app-security.txt
- group: agent
  href: https://artifacts.apis.io/kachink-app/well-known/kachink-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kachink-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/kachink-app/hosts/kachink-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kachink-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kachink-app/vendors/kachink-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kachink-app-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kachink.app/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://kachink.app/changelog
- group: auth
  href: https://artifacts.apis.io/kachink-app/security/kachink-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kachink-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kachink-app/security/kachink-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kachink-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kachink.app/
- group: docs
  title: ''
  type: APIReference
  url: https://kachink.app/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://kachink.app/install
- group: commercial
  title: ''
  type: Pricing
  url: https://kachink.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://kachink.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kachink.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kachink.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://kachink.app/signin
coverage:
  checked: '2026-11-13'
  detail: The developer portal provides HTML documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files are publicly accessible.
  evidence:
  - status: 200
    url: https://kachink.app/for/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kachink is a finance tracking service that integrates with AI chat clients like Claude and ChatGPT. It logs transactions conversationally, supports multi‑currency, recurring automation, and provides in‑chat dashboards. Users can sign in with Google, export CSVs, and keep their financial data private. Plans include a free tier for single‑currency tracking and a Pro tier for 30+ currencies and unlimited history.
image: https://kachink.app/og-image.svg
layout: provider
modified: '2026-11-13'
name: Kachink
nav: Providers
network: true
overview: 'Kachink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Personal Finance, Multi-Currency, and Software-as-a-Service.


  Kachink''s developer surface includes changelog, API reference, getting-started guide, pricing, engineering blog, signup flow, and 12 more developer resources.'
plans:
- name: Kachink Plans Pricing
  plan_count: 2
  slug: kachink-app-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 25.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kachink-app/kachink-app-2026-12-08T222305.png
security:
- kind: domain-security
  name: Kachink Domain Security
  slug: kachink-app-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Kachink Vulnerability Disclosure
  slug: kachink-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kachink-app
tags:
- Finance
- Artificial Intelligence
- Personal Finance
- Multi-Currency
- Software-as-a-Service
website: https://kachink.app/
---
