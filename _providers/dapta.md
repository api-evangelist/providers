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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Dapta Webhooks
  slug: dapta-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://dapta.ai/blog-posts/
- group: company
  title: ''
  type: BlogRSS
  url: https://dapta.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://dapta.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dapta.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dapta.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dapta.ai/fundamentals/how-to-create-an-account-in-dapta
- group: company
  title: ''
  type: Blog
  url: https://dapta.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://dapta.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://auth.dapta.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.dapta.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dapta.ai/dapta-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dapta.ai/dapta-privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://dapta.ai/contact-us-2/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dapta.ai
- group: agent
  href: https://artifacts.apis.io/dapta/mcp/dapta-mcp.yml
  title: Dapta MCP Server
  type: MCPServer
  url: mcp/dapta-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dapta/authentication/dapta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dapta-authentication.yml
- group: design
  href: https://artifacts.apis.io/dapta/asyncapi/dapta-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dapta-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dapta/conventions/dapta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dapta-conventions.yml
- group: design
  href: https://artifacts.apis.io/dapta/lifecycle/dapta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dapta-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dapta/llms/dapta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dapta-llms.txt
- group: auth
  href: https://artifacts.apis.io/dapta/security/dapta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dapta-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dapta/terms/dapta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dapta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dapta/privacy/dapta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dapta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dapta/eligibility/dapta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dapta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dapta/data-license/dapta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dapta-data-license.yml
created: '2026-07-17'
description: Dapta is a no-code AI voice and text agent platform for small and medium businesses, letting teams build AI phone agents, SMS and WhatsApp bots, meeting notetakers, and workflow automations in minutes without writing code. Voice agents answer inbound and place outbound calls in 20+ languages, qualify leads, book appointments, and handle support 24/7; text agents automate SMS and WhatsApp conversations; Flow Studio wires no-code automations across 1000+ tools with CRM connectors for HubSpot, Salesforce, and GoHighLevel. Dapta exposes a hosted, workspace-scoped Model Context Protocol (MCP) server at mcp.dapta.ai so AI clients such as Claude and Codex can drive a workspace, plus an outbound webhook surface for call, meeting, flow, and campaign events. The company is backed by 500 Global and says it serves 50,000+ businesses.
image: https://dapta.ai/wp-content/uploads/2025/02/og-tag.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dapta.ai over HTTP.
  name: Dapta MCP Server
  slug: dapta-ai
modified: '2026-10-06'
name: Dapta
nav: Providers
network: true
overview: 'Dapta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Voice AI, Conversational AI, and Automation.


  The Dapta catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Dapta''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, authentication, and 18 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 38.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.12
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 58.3
    operational_transparency: 26.2
  previous_composite: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dapta/dapta-2026-07-25T211214.png
security:
- kind: authentication
  name: Dapta Authentication
  slug: dapta-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dapta Domain Security
  slug: dapta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dapta
tags:
- Company
- AI Agents
- Voice AI
- Conversational AI
- Automation
- No-Code
- MCP
- Webhook
- CRM
- Small Business
website: https://dapta.ai
---
