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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official remote Model Context Protocol server for Linked Helper. AI assistants such as Claude, ChatGPT, Cursor and Codex connect over Streamable HTTP with a Bearer MCP token to see workspaces and Link
  name: Linked Helper MCP Server
  slug: linked-helper-mcp-server
artifact_total: 8
asyncapis:
- description: ''
  name: Linkedhelper Io Webhooks
  slug: linkedhelper-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/linkedhelper-io/mcp/linkedhelper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkedhelper-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/linkedhelper-io/rate-limits/linkedhelper-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkedhelper-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linkedhelper-io/plans/linkedhelper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkedhelper-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkedhelper-io/asyncapi/linkedhelper-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linkedhelper-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/linkedhelper-io/changelog/linkedhelper-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkedhelper-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkedhelper-io/conventions/linkedhelper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkedhelper-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/linkedhelper-io/llms/linkedhelper-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkedhelper-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkedhelper-io/well-known/linkedhelper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkedhelper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkedhelper-io/hosts/linkedhelper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkedhelper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/linkedhelper-io/integrations/linkedhelper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkedhelper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linkedhelper-io/vendors/linkedhelper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linkedhelper-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.linkedhelper.com/integrations/webhooks
- group: company
  title: ''
  type: Website
  url: https://www.linkedhelper.com/
- group: auth
  href: https://artifacts.apis.io/linkedhelper-io/security/linkedhelper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkedhelper-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://support.linkedhelper.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://support.linkedhelper.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.linkedhelper.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linkedhelper.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.linkedhelper.com/member/?login=true
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkedhelper.com/terms
- group: build
  title: ''
  type: Integrations
  url: https://www.linkedhelper.com/integrations/all-integrations
- group: docs
  href: https://artifacts.apis.io/linkedhelper-io/json-schema/linkedhelper-io-incoming-webhook-payload-schema.json
  title: Incoming webhook payload schema (provider-published)
  type: JSONSchema
  url: json-schema/linkedhelper-io-incoming-webhook-payload-schema.json
created: '2026-12-25'
description: 'Linked Helper is desktop LinkedIn automation software for lead generation, outreach and recruiting: multi-step campaigns (invitations, messages, follow-ups, endorsements, post engagement), profile collection from LinkedIn, Sales Navigator and Recruiter searches, AI-personalized messages, a built-in CRM, team workspaces with local or cloud-based storage, and data enrichment. Its machine surface is an official remote MCP server (Streamable HTTP, Bearer MCP token) that lets AI assistants manage accounts, campaigns, lists, inbox drafts, limits and statistics, plus incoming and outgoing campaign webhooks and native CRM integrations.'
image: https://www.linkedhelper.com/uploads/OG_Homepage_2cf3eb08ff.webp
json_schemas:
- name: Linked Helper incoming webhook payload
  property_count: 1
  slug: linkedhelper-io-incoming-webhook-payload
layout: provider
mcp_servers:
- description: Official remote MCP server for Linked Helper. Lets an MCP client (Claude, ChatGPT, Cursor, Codex) see workspaces and LinkedIn accounts, start/stop accounts and the campaigns runner, collect profiles f
  name: Linked Helper MCP Server
  slug: linked-helper-mcp-server
modified: '2026-12-25'
name: Linked Helper
nav: Providers
network: true
overview: 'Linked Helper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LinkedIn Automation, Lead Generation, Sales Automation, and Outreach.


  The Linked Helper catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Linked Helper''s developer surface includes changelog, documentation, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Linked Helper Plans Pricing
  plan_count: 4
  slug: linkedhelper-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Linked Helper Rate Limits
  slug: linkedhelper-io-rate-limits
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 38.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Linked Helper Authentication
  slug: linkedhelper-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Linked Helper Domain Security
  slug: linkedhelper-io-domain-security
  summary_line: TLSv1.3
slug: linkedhelper-io
tags:
- Company
- LinkedIn Automation
- Lead Generation
- Sales Automation
- Outreach
- Recruiting
- CRM Integration
- MCP
- Webhook
website: https://www.linkedhelper.com/
---
