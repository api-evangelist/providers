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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 1
  name: Primitive Agentic Access
  operation_count: 129
  slug: primitive-agentic-access
  summary_line: 129 operations · 76 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Manage your account settings, storage, and webhook secret
  name: Primitive Account API
  slug: primitive-account-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Agent signup and authentication
  name: Primitive Agent API
  slug: primitive-agent-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Browser-assisted CLI authentication
  name: Primitive CLI API
  slug: primitive-cli-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Public, no-account sandbox operations that mirror authenticated endpoints with synthetic data so an agent can learn the request and response shapes before signing up.
  name: Primitive Demo API
  slug: primitive-demo-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Unauthenticated entry point that lists the API base URL, how to obtain credentials, and the operations callable without a token.
  name: Primitive Discovery API
  slug: primitive-discovery-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Claim, verify, and manage email domains
  name: Primitive Domains API
  slug: primitive-domains-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: List, inspect, and manage received emails
  name: Primitive Emails API
  slug: primitive-emails-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Manage webhook endpoints that receive email events
  name: Primitive Endpoints API
  slug: primitive-endpoints-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Manage whitelist and blocklist filter rules
  name: Primitive Filters API
  slug: primitive-filters-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: 'Deploy JavaScript handlers that run on inbound mail. Each function is a single ESM module whose default export is an object with an async `fetch(request, env)` method, in the shape of a Workers-style '
  name: Primitive Functions API
  slug: primitive-functions-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Check inbound email setup and processing readiness
  name: Primitive Inbox API
  slug: primitive-inbox-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Durable org-scoped or function-scoped JSON key-value storage for agents and functions. Keys are caller-defined. Function scope is always addressed by the function id UUID, not by function name.
  name: Primitive Memories API
  slug: primitive-memories-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: 'Collect and pay stablecoin (USDC) payments with x402. Settlement is non-custodial: funds move directly from payer to payee on-chain via an EIP-3009 authorization the payer signs with their own key, an'
  name: Primitive Payments API
  slug: primitive-payments-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: 'The Agent Registry: ownable directories of agents, addressable by a registry-scoped handle. A registry''s publish policy (owner_only, request, or open) decides whether a publish lists immediately or pe'
  name: Primitive Registries API
  slug: primitive-registries-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: 'Recipient routing: route inbound mail to a single destination per recipient address. Rules bind an address pattern (exact or wildcard) to an endpoint; `function_id` routes an address to a function, mi'
  name: Primitive Routes API
  slug: primitive-routes-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Semantic and hybrid search across received and sent mail
  name: Primitive Search API
  slug: primitive-search-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Send outbound emails through the Primitive API
  name: Primitive Sending API
  slug: primitive-sending-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  conformant_ops: 0
  description: Operational endpoints such as the unauthenticated health/liveness probe.
  name: Primitive Service API
  slug: primitive-service-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  conformant_ops: 1
  description: Public Function template registry reads used to browse installable agent templates.
  name: Primitive Templates API
  slug: primitive-templates-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: Conversation threads spanning received and sent emails
  name: Primitive Threads API
  slug: primitive-threads-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: 'Wake scheduling: schedule and send typed wake commands to your own functions over real DKIM-signed email on a cron cadence, and manage the per-target allowlist that authorizes which senders may wake a'
  name: Primitive Wake API
  slug: primitive-wake-api
- baseURL: https://api.primitive.dev/v1
  baseurl_source: spec
  description: View and replay webhook delivery attempts
  name: Primitive Webhook Deliveries API
  slug: primitive-webhook-deliveries-api
artifact_total: 53
asyncapis:
- description: ''
  name: Primitive Webhooks
  slug: primitive-webhooks
collections:
- collection_type: open
  name: Primitive Account API
  slug: open-primitive-account-api
- collection_type: open
  name: Primitive Account Agent API
  slug: open-primitive-agent-api
- collection_type: open
  name: Primitive Account CLI API
  slug: open-primitive-cli-api
- collection_type: open
  name: Primitive Account Demo API
  slug: open-primitive-demo-api
- collection_type: open
  name: Primitive Account Discovery API
  slug: open-primitive-discovery-api
- collection_type: open
  name: Primitive Account Domains API
  slug: open-primitive-domains-api
- collection_type: open
  name: Primitive Account Emails API
  slug: open-primitive-emails-api
- collection_type: open
  name: Primitive Account Endpoints API
  slug: open-primitive-endpoints-api
- collection_type: open
  name: Primitive Account Filters API
  slug: open-primitive-filters-api
- collection_type: open
  name: Primitive Account Functions API
  slug: open-primitive-functions-api
- collection_type: open
  name: Primitive Account Inbox API
  slug: open-primitive-inbox-api
- collection_type: open
  name: Primitive Account Memories API
  slug: open-primitive-memories-api
- collection_type: open
  name: Primitive Account Payments API
  slug: open-primitive-payments-api
- collection_type: open
  name: Primitive Account Registries API
  slug: open-primitive-registries-api
- collection_type: open
  name: Primitive Account Routes API
  slug: open-primitive-routes-api
- collection_type: open
  name: Primitive Account Search API
  slug: open-primitive-search-api
- collection_type: open
  name: Primitive Account Sending API
  slug: open-primitive-sending-api
- collection_type: open
  name: Primitive Account Service API
  slug: open-primitive-service-api
- collection_type: open
  name: Primitive Account Templates API
  slug: open-primitive-templates-api
- collection_type: open
  name: Primitive Account Threads API
  slug: open-primitive-threads-api
- collection_type: open
  name: Primitive Account Wake API
  slug: open-primitive-wake-api
- collection_type: open
  name: Primitive Account Webhook Deliveries API
  slug: open-primitive-webhook-deliveries-api
common:
- group: auth
  href: https://artifacts.apis.io/primitive/security/primitive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primitive-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/primitive/overview
- group: other
  href: https://artifacts.apis.io/primitive/capabilities/primitive-capability-edges.yml
  title: Primitive Business Capability Map
  type: CapabilityMap
  url: capabilities/primitive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/primitive/skills/primitive-chat.md
  title: ''
  type: AgentSkill
  url: skills/primitive-chat.md
- group: agent
  href: https://artifacts.apis.io/primitive/mcp/primitive-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/primitive-mcp.yml
- group: other
  href: https://artifacts.apis.io/primitive/overlays/primitive-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/primitive-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/primitive/a2a/primitive-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/primitive-a2a.yml
created: '2026-07-17'
description: Primitive is a company surfaced as a portfolio company of y-combinator and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
layout: provider
mcp_servers:
- description: Remote MCP server at www.primitive.dev over streamable HTTP; 14 tools listed.
  name: Primitive MCP Server
  slug: dev-primitive-email
modified: '2026-07-17'
name: Primitive
nav: Providers
network: true
overview: 'Primitive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Agent API, CLI API, and 19 more. Tagged areas include Company and A2A.


  The Primitive catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Primitive API Rules
  rule_count: 72
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 15
  slug: primitive-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 28.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 19.5
    catalog_earned_first_party: 0.0
    catalog_gap: 95.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 64.9
    developer_ergonomics: 17.4
    discoverability: 38.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Primitive Authentication
  slug: primitive-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Primitive Domain Security
  slug: primitive-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Primitive Vulnerability Disclosure
  slug: primitive-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: primitive-chat
  slug: primitive-chat
  url: https://artifacts.apis.io/primitive/skills/primitive-chat.md
- name: primitive-inbox
  slug: primitive-inbox
  url: https://artifacts.apis.io/primitive/skills/primitive-inbox.md
slug: primitive
tags:
- Company
- A2A
---
