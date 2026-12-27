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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Framezone life‑dashboard application, providing access to features such as planning, habits, finance and health data.
  name: Framezone API
  slug: framezone-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/framezone-app/plans/framezone-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/framezone-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/framezone-app/changelog/framezone-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/framezone-app-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://framezone.app/security
- group: agent
  href: https://artifacts.apis.io/framezone-app/llms/framezone-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/framezone-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/framezone-app/mcp/framezone-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/framezone-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/framezone-app/well-known/framezone-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/framezone-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/framezone-app/hosts/framezone-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/framezone-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/framezone-app/vendors/framezone-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/framezone-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framezone.app/terms
- group: auth
  title: ''
  type: Security
  url: https://framezone.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framezone.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://framezone.app/pricing
- group: start
  title: ''
  type: Login
  url: https://framezone.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://framezone.app/changelog
- group: auth
  href: https://artifacts.apis.io/framezone-app/security/framezone-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/framezone-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/framezone-app/security/framezone-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/framezone-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/framezone-app/security/framezone-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framezone-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://framezone.app/
coverage:
  checked: '2026-11-08'
  detail: Provider documentation is public HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://framezone.app/learn
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Framezone is a life‑dashboard application that helps users plan their day, track habits, manage money, and monitor health in a single calm interface. It offers task management, habit tracking, financial overview, and training logs, with early‑access free usage and AI‑assistant integration via MCP connectors.
image: https://framezone.app/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at framezone.app.
  name: Framezone MCP Server
  slug: framezone-app-mcp-yml
modified: '2026-11-08'
name: Framezone
nav: Providers
network: true
overview: 'Framezone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dashboards, Productivity, Finance, and Health.


  Framezone''s developer surface includes changelog, pricing, and 16 more developer resources.'
plans:
- name: Framezone Plans Pricing
  plan_count: 3
  slug: framezone-app-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 23.8
  previous_composite: 26.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/framezone-app/framezone-app-2026-12-08T210707.png
security:
- kind: domain-security
  name: Framezone Domain Security
  slug: framezone-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Framezone Vulnerability Disclosure
  slug: framezone-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Framezone Trust Center
  slug: framezone-app-trust-center
  summary_line: trust center published
slug: framezone-app
tags:
- Company
- Dashboards
- Productivity
- Finance
- Health
website: https://framezone.app/
---
