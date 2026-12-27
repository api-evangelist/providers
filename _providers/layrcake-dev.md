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
- description: Outcome-oriented GTM API for AI agents.
  name: Layrcake API
  slug: layrcake-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/layrcake-dev/changelog/layrcake-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/layrcake-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/layrcake-dev/conformance/layrcake-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layrcake-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layrcake-dev/llms/layrcake-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layrcake-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/layrcake-dev/mcp/layrcake-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/layrcake-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/layrcake-dev/well-known/layrcake-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layrcake-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/layrcake-dev/hosts/layrcake-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layrcake-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/layrcake-dev/vendors/layrcake-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layrcake-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/layrcake-dev/packages/layrcake-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/layrcake-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/layrcake-dev/packages/layrcake-dev-packages.yml
  title: ''
  type: Packages
  url: packages/layrcake-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/layrcake-dev/authentication/layrcake-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layrcake-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/layrcake-dev/security/layrcake-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layrcake-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layrcake.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://layrcake.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.layrcake.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.layrcake.dev/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://layrcake.dev/guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layrcake.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layrcake.dev/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.layrcake.dev/openapi.json
  - status: 401
    url: https://app.layrcake.dev/api/mcp
  - status: 401
    url: https://api.layrcake.dev/mcp
  - status: 401
    url: https://api.layrcake.dev/v1/graphql
  - status: 200
    url: https://layrcake.dev/
  reason: partner-login
  state: gated
created: '2026-11-15'
description: Layrcake provides a single API that unifies multiple outbound marketing and sales tools, enabling AI agents to perform go‑to‑market activities such as company and lead discovery, data enrichment, email verification, intent signals, and campaign execution. The platform aggregates specialist providers behind one key, offering warm‑mailbox domains, suppression handling, and detailed analytics, while keeping humans in control of approvals and compliance. It targets AI‑driven outreach workflows, simplifying integration and reducing the need for multiple API keys and billing accounts.
image: https://layrcake.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.layrcake.dev.
  name: Layrcake MCP Server
  slug: layrcake-dev-mcp-yml
modified: '2026-11-15'
name: Layrcake
nav: Providers
network: true
overview: 'Layrcake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Outreach, Automation, and Software-as-a-Service.


  Layrcake''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 24.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 25.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layrcake-dev/layrcake-dev-2026-12-08T224054.png
security:
- kind: authentication
  name: Layrcake Authentication
  slug: layrcake-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Layrcake Domain Security
  slug: layrcake-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layrcake-dev
tags:
- Artificial Intelligence
- Marketing
- Outreach
- Automation
- Software-as-a-Service
website: https://layrcake.dev/
---
