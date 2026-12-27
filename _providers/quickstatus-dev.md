---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API for uptime monitoring, status pages, and MCP server checks.
  name: QuickStatus API
  slug: quickstatus-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/quickstatus-dev/plans/quickstatus-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quickstatus-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/quickstatus-dev/authentication/quickstatus-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quickstatus-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/quickstatus-dev/llms/quickstatus-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quickstatus-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/quickstatus-dev/hosts/quickstatus-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quickstatus-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/quickstatus-dev/vendors/quickstatus-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quickstatus-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quickstatus.dev/
- group: start
  title: ''
  type: Login
  url: https://quickstatus.dev/app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nsakenov
- group: operate
  title: ''
  type: ChangeLog
  url: https://quickstatus.dev/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.quickstatus.dev`
- group: auth
  href: https://artifacts.apis.io/quickstatus-dev/security/quickstatus-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickstatus-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quickstatus.dev
- group: docs
  title: ''
  type: Documentation
  url: https://quickstatus.dev/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://quickstatus.dev/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://quickstatus.dev/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quickstatus.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quickstatus.dev/privacy/
- group: company
  title: ''
  type: Blog
  url: https://quickstatus.dev/blog/
- group: operate
  title: ''
  type: Support
  url: https://quickstatus.dev/#support
coverage:
  checked: '2026-12-19'
  detail: Docs page does not provide an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://quickstatus.dev/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: QuickStatus.dev provides uptime monitoring and status page services for websites, APIs, cron jobs, and MCP servers. Users can create free checks (up to 10) with a five‑minute interval, or upgrade to Pro for more frequent checks, additional regions, and higher limits. The platform also offers a status page that automatically reflects the health of monitored endpoints, helping teams communicate incidents. It integrates with popular tools via webhooks and supports custom alerts. QuickStatus.dev aims to simplify reliability engineering for developers and operations teams.
image: https://quickstatus.dev/og-home-v6.png?v=6
layout: provider
modified: '2026-12-19'
name: QuickStatus.dev
nav: Providers
network: true
overview: 'QuickStatus.dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Uptime Monitoring, Status Pages, API Monitoring, and MCP Server.


  QuickStatus.dev''s developer surface includes authentication, changelog, documentation, API reference, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: QuickStatus.dev Plans Pricing
  plan_count: 4
  slug: quickstatus-dev-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: QuickStatus.dev Authentication
  slug: quickstatus-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QuickStatus.dev Domain Security
  slug: quickstatus-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quickstatus-dev
tags:
- Company
- Uptime Monitoring
- Status Pages
- API Monitoring
- MCP Server
website: https://quickstatus.dev
---
