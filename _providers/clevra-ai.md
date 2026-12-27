---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless JSON-RPC over POST) that lets Claude, ChatGPT and other MCP clients read and act on a company's Clevra data -- clients, jobs, schedules
  name: Clevra MCP Server
  slug: clevra-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/clevra-ai/rate-limits/clevra-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clevra-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clevra-ai/plans/clevra-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clevra-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clevra-ai/conventions/clevra-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clevra-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/clevra-ai/conventions/clevra-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clevra-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clevra-ai/authentication/clevra-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clevra-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/clevra-ai/lifecycle/clevra-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clevra-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clevra-ai/errors/clevra-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clevra-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clevra-ai/conformance/clevra-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clevra-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clevra-ai/llms/clevra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clevra-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/clevra-ai/mcp/clevra-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clevra-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clevra-ai/well-known/clevra-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clevra-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clevra-ai/hosts/clevra-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clevra-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/clevra-ai/integrations/clevra-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clevra-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clevra-ai/vendors/clevra-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clevra-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clevra-ai/security/clevra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clevra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clevra.ai/
- group: docs
  title: Clevra MCP server documentation
  type: Documentation
  url: https://clevra.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://help.clevra.ai/en/topics/get-started/
- group: operate
  title: ''
  type: Support
  url: https://help.clevra.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://clevra.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clevra.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.clevra.ai/register?plan=pro&intent=trial&period=yearly
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clevra.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clevra.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://clevra.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://clevra.ai/faqs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clevra-ai
- group: other
  title: ''
  type: X
  url: https://x.com/clevra_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Clevra_ai
- group: commercial
  href: https://artifacts.apis.io/clevra-ai/terms/clevra-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clevra-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clevra-ai/privacy/clevra-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clevra-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clevra-ai/eligibility/clevra-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clevra-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clevra-ai/ai-preferences/clevra-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clevra-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clevra-ai/data-license/clevra-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clevra-ai-data-license.yml
created: '2026-11-04'
description: Clevra (Clevra Inc.) is field service management software for small trade and contractor businesses, covering HVAC, plumbing, electrical, construction, inspection and 50+ other trades. One app handles request forms, quoting and estimates, client CRM, scheduling, jobs and visits, checklists, inspection reports, a technician app, invoicing, online payments, a client portal, job costing, QuickBooks sync, time tracking and insights, plus an AI business assistant. Clevra publishes a remote MCP server (https://app.clevra.ai/api/mcp, OAuth sign-in) so Claude, ChatGPT and other MCP clients can query jobs, schedules, invoices and clients and draft estimates or book visits within the user's role.
image: https://cdn.prod.website-files.com/68cc7b624d83b2e8ad5f6676/69bde10487c4d9929932ed0a_clevra_logo_256.png
layout: provider
mcp_servers:
- description: Clevra's official remote MCP server for its field service management platform. Tools are as DOCUMENTED on clevra.ai/mcp; tools/list was not observed because the endpoint requires OAuth sign-in.
  name: Clevra MCP Server
  slug: clevra-mcp-server
modified: '2026-11-04'
name: Clevra
nav: Providers
network: true
overview: 'Clevra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Field Service Management, Contractors, Scheduling, and Invoicing.


  Clevra''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Clevra Plans Pricing
  plan_count: 4
  slug: clevra-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Clevra Rate Limits
  slug: clevra-ai-rate-limits
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 36.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: first-party
    mcp: first-party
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
security:
- kind: authentication
  name: Clevra Authentication
  slug: clevra-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clevra Domain Security
  slug: clevra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clevra-ai
tags:
- Company
- Field Service Management
- Contractors
- Scheduling
- Invoicing
- Payments
- CRM
- MCP
- AI Assistant
website: https://clevra.ai/
---
