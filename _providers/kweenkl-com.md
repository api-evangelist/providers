---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Push notification delivery to iPhones via simple webhooks or a hosted MCP server, enabling AI agents like Claude, ChatGPT, and custom autonomous agents to send real‑time alerts to users.
  name: Kweenkl API
  slug: kweenkl-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kweenkl-com/mcp/kweenkl-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kweenkl-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kweenkl-com/well-known/kweenkl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kweenkl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kweenkl-com/hosts/kweenkl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kweenkl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kweenkl-com/vendors/kweenkl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kweenkl-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kweenkl.com/terms.html
- group: auth
  href: https://artifacts.apis.io/kweenkl-com/security/kweenkl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kweenkl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kweenkl.com/
coverage:
  checked: '2026-11-14'
  detail: Provider documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 200
    url: https://kweenkl.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kweenkl provides push notification delivery to iPhones via simple webhooks or a hosted MCP server, enabling AI agents like Claude, ChatGPT, and custom autonomous agents to send real‑time alerts to users. The service integrates with popular automation platforms such as Zapier, Make, and n8n, and offers a free tier with up to 100 notifications per day. It targets developers and power users who need instant, code‑free notification capabilities for workflows, monitoring, and AI‑driven tasks.
image: https://kweenkl.com/kweenkl-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.kweenkl.com.
  name: Kweenkl MCP Server
  slug: kweenkl-com-mcp-yml
modified: '2026-11-14'
name: Kweenkl
nav: Providers
network: true
overview: Kweenkl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Notification, AI Agents, Webhook, and Automation.
random_paper: 37
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kweenkl-com/kweenkl-com-2026-12-08T223645.png
security:
- kind: domain-security
  name: Kweenkl Domain Security
  slug: kweenkl-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kweenkl-com
tags:
- Company
- Notification
- AI Agents
- Webhook
- Automation
website: https://kweenkl.com/
---
