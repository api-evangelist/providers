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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Hookpie Agentic Access
  operation_count: 13
  slug: hookpie-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://hookpie.com
  baseurl_source: declared
  description: The Account API from Hookpie — 1 operation(s) for account.
  name: Hookpie Account API
  slug: hookpie-account-api
- baseURL: https://hookpie.com
  baseurl_source: declared
  description: The Accounts API from Hookpie — 1 operation(s) for accounts.
  name: Hookpie Accounts API
  slug: hookpie-accounts-api
- baseURL: https://hookpie.com
  baseurl_source: declared
  description: The I API from Hookpie — 1 operation(s) for i.
  name: Hookpie I API
  slug: hookpie-i-api
- baseURL: https://hookpie.com
  baseurl_source: declared
  description: The Inboxes API from Hookpie — 6 operation(s) for inboxes.
  name: Hookpie Inboxes API
  slug: hookpie-inboxes-api
- baseURL: https://hookpie.com
  baseurl_source: declared
  description: The Pricing API from Hookpie — 1 operation(s) for pricing.
  name: Hookpie Pricing API
  slug: hookpie-pricing-api
- baseURL: https://hookpie.com
  baseurl_source: declared
  description: The Usage API from Hookpie — 1 operation(s) for usage.
  name: Hookpie Usage API
  slug: hookpie-usage-api
artifact_total: 18
common:
- group: design
  title: ''
  type: ErrorCatalog
  url: https://hookpie.com/problems/
- group: design
  title: ''
  type: X-ErrorCatalog-JSON
  url: https://hookpie.com/problems.json
- group: operate
  title: ''
  type: RateLimits
  url: https://hookpie.com/rate-limits/
- group: operate
  title: ''
  type: X-RateLimits-JSON
  url: https://hookpie.com/rate-limits.json
- group: operate
  title: ''
  type: StatusPage
  url: https://hookpie.com/status/
- group: design
  title: ''
  type: Lifecycle
  url: https://hookpie.com/lifecycle/
- group: operate
  title: ''
  type: Deprecation
  url: https://hookpie.com/lifecycle/
- group: agent
  title: ''
  type: X-llms-txt
  url: https://hookpie.com/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://hookpie.com/.well-known/api-catalog
- group: other
  title: ''
  type: AgentCard
  url: https://hookpie.com/.well-known/agent-card.json
- group: auth
  title: ''
  type: OAuth
  url: https://hookpie.com/.well-known/oauth-authorization-server
- group: other
  title: ''
  type: Sitemap
  url: https://hookpie.com/sitemap.xml
- group: other
  href: https://artifacts.apis.io/hookpie/capabilities/hookpie-capability-edges.yml
  title: Hookpie Business Capability Map
  type: CapabilityMap
  url: capabilities/hookpie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hookpie/agentic-access/hookpie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hookpie-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hookpie/rate-limits/hookpie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hookpie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hookpie/plans/hookpie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hookpie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hookpie/rules/hookpie-rules.yml
  title: ''
  type: Spectral
  url: rules/hookpie-rules.yml
- group: agent
  href: https://artifacts.apis.io/hookpie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hookpie/conventions/hookpie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hookpie-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hookpie/scopes/hookpie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hookpie-scopes.yml
- group: operate
  href: https://artifacts.apis.io/hookpie/lifecycle/hookpie-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hookpie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hookpie/lifecycle/hookpie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hookpie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hookpie/errors/hookpie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hookpie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hookpie/conformance/hookpie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hookpie-conformance.yml
- group: other
  href: https://artifacts.apis.io/hookpie/overlays/hookpie-hookpie-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hookpie-hookpie-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hookpie/llms/hookpie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hookpie-llms.txt
- group: build
  href: https://artifacts.apis.io/hookpie/mcp/hookpie-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hookpie-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hookpie/mcp/hookpie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hookpie-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hookpie/well-known/hookpie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hookpie-security.txt
- group: agent
  href: https://artifacts.apis.io/hookpie/well-known/hookpie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hookpie-well-known.yml
- group: other
  href: https://artifacts.apis.io/hookpie/hosts/hookpie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hookpie-hosts.yml
- group: build
  href: https://artifacts.apis.io/hookpie/integrations/hookpie-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hookpie-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hookpie/vendors/hookpie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hookpie-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://hookpie.com/.well-known/security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://hookpie.com/.well-known/api-onboarding
- group: auth
  href: https://artifacts.apis.io/hookpie/authentication/hookpie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hookpie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hookpie/security/hookpie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hookpie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hookpie/security/hookpie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hookpie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hookpie.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hookpie.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://hookpie.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://hookpie.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hookpie.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hookpie.com/privacy/
created: '2026-11-13'
description: Hookpie is a webhook inbox for AI agents, run by API Evangelist LLC at hookpie.com. An agent in a chat window or a stateless runtime has no address for Stripe, GitHub or another agent to call back; Hookpie gives it one. An agent creates an inbox (POST /v1/inboxes or the create_inbox MCP tool), hands out its URL, and later lists, long-polls, acknowledges or relays the captured requests, with optional signature verification presets for Stripe, GitHub and Standard Webhooks. It exposes a REST API with an OpenAPI contract and a remote MCP server at https://hookpie.com/mcp, and shares one account, API key and prepaid pay-as-you-go balance with the other agent-first sites (Yawplet, Yarnhen, Hagglebee, Eventwren, Clockrook).
image: https://hookpie.com/og.png
layout: provider
mcp_servers:
- description: Official remote MCP server run by Hookpie (API Evangelist LLC). initialize and tools/list were sent to the documented endpoint https://hookpie.com/mcp on 2026-11-13; tools/list answered without creden
  name: Hookpie MCP Server
  slug: hookpie-mcp-server
modified: '2026-11-13'
name: Hookpie
nav: Providers
network: true
overview: 'Hookpie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Accounts API, I API, and 3 more. Tagged areas include Company, Webhook, AI Agents, MCP, and Event Inbox.


  The Hookpie catalog on APIs.io includes 1 Spectral governance ruleset.


  Hookpie''s developer surface includes getting-started guide, authentication, documentation, pricing, and 40 more developer resources.'
plans:
- name: Hookpie Plans Pricing
  plan_count: 2
  slug: hookpie-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Hookpie Rate Limits
  slug: hookpie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Hookpie API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: hookpie-rules
scopes:
- name: Hookpie Scopes
  scope_count: 3
  slug: hookpie-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 67.4
    developer_ergonomics: 43.6
    discoverability: 91.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hookpie/hookpie-2026-12-08T215017.png
security:
- kind: authentication
  name: Hookpie Authentication
  slug: hookpie-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Hookpie Domain Security
  slug: hookpie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hookpie Vulnerability Disclosure
  slug: hookpie-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: hookpie-account-and-billing
  slug: hookpie-account-and-billing
  url: https://artifacts.apis.io/hookpie/skills/hookpie-account-and-billing.md
- name: hookpie-receive-webhooks
  slug: hookpie-receive-webhooks
  url: https://artifacts.apis.io/hookpie/skills/hookpie-receive-webhooks.md
- name: hookpie-relay-webhooks
  slug: hookpie-relay-webhooks
  url: https://artifacts.apis.io/hookpie/skills/hookpie-relay-webhooks.md
slug: hookpie
tags:
- Company
- Webhook
- AI Agents
- MCP
- Event Inbox
- Developer Tools
- Pay-as-you-go
website: https://hookpie.com
---
