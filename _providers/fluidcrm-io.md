---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
  score: 17.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A REST API to read and write Fluid CRM workspace data (contacts, companies, deals, activities, reminders, labels), plus bulk create, lead ingestion (POST /ingest) and outgoing webhooks on 16 events. A
  name: Fluid CRM API
  slug: fluid-crm-api
- description: Remote MCP server that lets AI assistants such as Claude and ChatGPT find, create and update deals, contacts, companies, reminders and activities as the signed-in Fluid user (no delete tools). OAuth-p
  name: Fluid CRM MCP Server
  slug: fluid-crm-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/fluidcrm-io/rate-limits/fluidcrm-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluidcrm-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluidcrm-io/plans/fluidcrm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluidcrm-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluidcrm-io/conventions/fluidcrm-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fluidcrm-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fluidcrm-io/conventions/fluidcrm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fluidcrm-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fluidcrm-io/authentication/fluidcrm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluidcrm-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fluidcrm-io/lifecycle/fluidcrm-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fluidcrm-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fluidcrm-io/errors/fluidcrm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluidcrm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluidcrm-io/conformance/fluidcrm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluidcrm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluidcrm-io/llms/fluidcrm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluidcrm-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluidcrm-io/mcp/fluidcrm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fluidcrm-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fluidcrm-io/well-known/fluidcrm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluidcrm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluidcrm-io/hosts/fluidcrm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fluidcrm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fluidcrm-io/integrations/fluidcrm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fluidcrm-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fluidcrm-io/vendors/fluidcrm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fluidcrm-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fluidcrm-io/security/fluidcrm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluidcrm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fluidcrm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fluid-crm.gitbook.io/fluid-crm-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.fluidcrm.io/api-docs
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.fluidcrm.io/faq
- group: company
  title: ''
  type: Blog
  url: https://fluidcrm.io/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.fluidcrm.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fluidcrm.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.fluidcrm.io/auth?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fluidcrm.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fluidcrm.io/privacy-policy
- group: company
  title: ''
  type: About
  url: https://fluidcrm.io/blog/about-fluid-crm/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fluidcrm
coverage:
  checked: '2026-12-25'
  detail: Fluid CRM documents a REST API at https://api.fluidcrm.io/v1 (about 20 operations, 16 webhook events) only as a rendered HTML reference page at fluidcrm.io/api-docs and GitBook prose, with no OpenAPI, AsyncAPI or Postman file on the docs, the API host or its GitHub org, and its remote MCP server at mcp.fluidcrm.io/mcp answers tools/list with 401 (OAuth via Supabase).
  evidence:
  - status: 200
    url: https://www.fluidcrm.io/api-docs
  - status: 404
    url: https://api.fluidcrm.io/openapi.json
  - status: 404
    url: https://www.fluidcrm.io/openapi.json
  - status: 401
    url: https://mcp.fluidcrm.io/mcp
  - status: 200
    url: https://mcp.fluidcrm.io/.well-known/oauth-protected-resource
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Fluid CRM is a simple sales CRM for agencies, consultants and B2B teams of 1 to 10 that you update by telling Claude or ChatGPT. It connects to AI assistants over MCP so users can find deals, add contacts, move pipeline stages, log activity and set reminders in plain language, alongside a visual pipeline, lead capture forms, in-app automations, revenue forecasting, custom fields, and a REST API with webhooks on every plan. Founded in November 2025 by Omar Abdalla in the Helsinki region of Finland, it is self-funded and made and hosted in the EU.
image: https://www.fluidcrm.io/og-image.jpg?v=2
layout: provider
mcp_servers:
- description: 'Official remote MCP server (connector) for Claude and ChatGPT. It reads and updates Fluid CRM workspaces, pipelines, deals, contacts, companies, reminders and activities as the signed-in user. It has '
  name: Fluid CRM MCP Server
  slug: fluid-crm-mcp-server
modified: '2026-12-25'
name: Fluid CRM
nav: Providers
network: true
overview: 'Fluid CRM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Sales, Sales Pipeline, and MCP.


  Fluid CRM''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Fluid CRM Plans Pricing
  plan_count: 2
  slug: fluidcrm-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Fluid CRM Rate Limits
  slug: fluidcrm-io-rate-limits
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 31.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 33.3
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fluid CRM Authentication
  slug: fluidcrm-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fluid CRM Domain Security
  slug: fluidcrm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fluidcrm-io
tags:
- Company
- CRM
- Sales
- Sales Pipeline
- MCP
- AI Assistant
- Webhook
- Small Business
website: https://www.fluidcrm.io/
---
