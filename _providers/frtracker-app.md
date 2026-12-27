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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for FRTracker – monitoring changes to federal regulations.
  name: FRTracker API
  slug: frtracker-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/frtracker-app/conformance/frtracker-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frtracker-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frtracker-app/llms/frtracker-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frtracker-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/frtracker-app/mcp/frtracker-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frtracker-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/frtracker-app/well-known/frtracker-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frtracker-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/frtracker-app/hosts/frtracker-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frtracker-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/frtracker-app/vendors/frtracker-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frtracker-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frtracker.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frtracker.app/privacy
- group: start
  title: ''
  type: Login
  url: https://frtracker.app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://frtracker.app/login?next=/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://frtracker.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://frtracker.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://frtracker.app/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://frtracker.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/frtracker-app/authentication/frtracker-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frtracker-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/frtracker-app/security/frtracker-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frtracker-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frtracker.app/
created: '2026-11-08'
description: Federal Regulatory Tracker (FRTracker) is a public, independent platform that aggregates and structures U.S. federal regulatory data. It extracts obligations from the Federal Register, tracks changes in the Code of Federal Regulations, and provides searchable, inspectable evidence of rulemaking processes. The service offers APIs, CSV exports, and custom research reports for compliance teams, attorneys, researchers, and trade associations, aiming to make regulatory intelligence transparent and actionable.
image: https://frtracker.app/og/default
layout: provider
mcp_servers:
- description: Remote MCP server at frtracker.app.
  name: Federal Regulatory Tracker MCP Server
  slug: frtracker-app-mcp-yml
modified: '2026-11-08'
name: Federal Regulatory Tracker
nav: Providers
network: true
overview: 'Federal Regulatory Tracker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Regulatory Research, Data Services, and Federal Register.


  Federal Regulatory Tracker''s developer surface includes changelog, engineering blog, getting-started guide, API reference, authentication, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frtracker-app/frtracker-app-2026-12-08T210926.png
security:
- kind: authentication
  name: Federal Regulatory Tracker Authentication
  slug: frtracker-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Federal Regulatory Tracker Domain Security
  slug: frtracker-app-domain-security
  summary_line: TLSv1.3
slug: frtracker-app
tags:
- Regulatory Research
- Data Services
- Federal Register
website: https://frtracker.app/
---
