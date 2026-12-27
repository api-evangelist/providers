---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for working with a company's jobs and job items (photos, videos and voice notes) in JobSnapper, used to pull new photos into other tools, create jobs from scheduling apps, and star items or m
  name: JobSnapper API
  slug: jobsnapper-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/jobsnapper-io/plans/jobsnapper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobsnapper-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobsnapper-io/conventions/jobsnapper-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jobsnapper-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/jobsnapper-io/conventions/jobsnapper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobsnapper-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jobsnapper-io/authentication/jobsnapper-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobsnapper-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/jobsnapper-io/lifecycle/jobsnapper-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jobsnapper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jobsnapper-io/lifecycle/jobsnapper-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jobsnapper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jobsnapper-io/errors/jobsnapper-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobsnapper-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobsnapper-io/conformance/jobsnapper-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobsnapper-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobsnapper-io/mcp/jobsnapper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobsnapper-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobsnapper-io/well-known/jobsnapper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobsnapper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobsnapper-io/hosts/jobsnapper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jobsnapper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jobsnapper-io/integrations/jobsnapper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jobsnapper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jobsnapper-io/vendors/jobsnapper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jobsnapper-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jobsnapper-io/security/jobsnapper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobsnapper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobsnapper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jobsnapper.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://jobsnapper.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://jobsnapper.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://jobsnapper.io/docs/support
- group: commercial
  title: ''
  type: Pricing
  url: https://jobsnapper.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jobsnapper.io/start
- group: start
  title: ''
  type: Login
  url: https://jobsnapper.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobsnapper.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobsnapper.io/privacy
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://jobsnapper.io/docs/ai-assistants
created: '2026-12-25'
description: JobSnapper collects contractor job photos from WhatsApp and files them by job. Crews send photos, videos and voice notes on WhatsApp the way they already do; JobSnapper asks which job each one belongs to and files it there, so owners, managers and marketing agencies can find, check, star and request items on the website and turn them into project pages and social posts. It offers a REST API (Bearer API keys starting with jsk_) for Zapier, n8n and developers, plus an MCP connection for AI assistants such as ChatGPT and Claude. Plans are priced by crew size and come with a 14-day free trial.
image: https://jobsnapper.io/og.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at jobsnapper.io requiring OAuth; 28 tools listed.
  name: JobSnapper MCP Server
  slug: jobsnapper-mcp-server
modified: '2026-12-25'
name: JobSnapper
nav: Providers
network: true
overview: 'JobSnapper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Contractors, Photo Management, and WhatsApp.


  JobSnapper''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: JobSnapper Plans Pricing
  plan_count: 3
  slug: jobsnapper-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: JobSnapper Rate Limits
  slug: jobsnapper-io-rate-limits
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: JobSnapper Authentication
  slug: jobsnapper-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: JobSnapper Domain Security
  slug: jobsnapper-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jobsnapper-io
tags:
- Company
- Construction
- Contractors
- Photo Management
- WhatsApp
- MCP
- Marketing
website: https://jobsnapper.io/
---
