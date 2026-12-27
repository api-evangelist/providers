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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: cloudforbots-com Agentic Access
  operation_count: 60
  slug: cloudforbots-com-agentic-access
  summary_line: 60 operations · 48 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The agent-wake API from cloudforbots-com — 4 operation(s) for agent-wake.
  name: cloudforbots-com Agent Wake API
  slug: cloudforbots-com-agent-wake-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The approval-rules API from cloudforbots-com — 6 operation(s) for approval-rules.
  name: cloudforbots-com Approval Rules API
  slug: cloudforbots-com-approval-rules-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The audit API from cloudforbots-com — 1 operation(s) for audit.
  name: cloudforbots-com Audit API
  slug: cloudforbots-com-audit-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The browser API from cloudforbots-com — 1 operation(s) for browser.
  name: cloudforbots-com Browser API
  slug: cloudforbots-com-browser-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The budget-guard API from cloudforbots-com — 6 operation(s) for budget-guard.
  name: cloudforbots-com Budget Guard API
  slug: cloudforbots-com-budget-guard-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The bus API from cloudforbots-com — 2 operation(s) for bus.
  name: cloudforbots-com Bus API
  slug: cloudforbots-com-bus-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The coordination API from cloudforbots-com — 2 operation(s) for coordination.
  name: cloudforbots-com Coordination API
  slug: cloudforbots-com-coordination-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The cron API from cloudforbots-com — 1 operation(s) for cron.
  name: cloudforbots-com Cron API
  slug: cloudforbots-com-cron-api
- baseURL: https://approve.cloudforbots.com
  baseurl_source: declared
  description: The Key API from cloudforbots-com — 1 operation(s) for key.
  name: cloudforbots-com Key API
  slug: cloudforbots-com-key-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The ledger API from cloudforbots-com — 1 operation(s) for ledger.
  name: cloudforbots-com Ledger API
  slug: cloudforbots-com-ledger-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The loop-breaker API from cloudforbots-com — 4 operation(s) for loop-breaker.
  name: cloudforbots-com Loop Breaker API
  slug: cloudforbots-com-loop-breaker-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The queue API from cloudforbots-com — 1 operation(s) for queue.
  name: cloudforbots-com Queue API
  slug: cloudforbots-com-queue-api
- baseURL: https://approve.cloudforbots.com
  baseurl_source: declared
  description: The Run API from cloudforbots-com — 9 operation(s) for run.
  name: cloudforbots-com Run API
  slug: cloudforbots-com-run-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The run-memory API from cloudforbots-com — 5 operation(s) for run-memory.
  name: cloudforbots-com Run Memory API
  slug: cloudforbots-com-run-memory-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The sandbox API from cloudforbots-com — 1 operation(s) for sandbox.
  name: cloudforbots-com Sandbox API
  slug: cloudforbots-com-sandbox-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The secrets API from cloudforbots-com — 2 operation(s) for secrets.
  name: cloudforbots-com Secrets API
  slug: cloudforbots-com-secrets-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The storage API from cloudforbots-com — 3 operation(s) for storage.
  name: cloudforbots-com Storage API
  slug: cloudforbots-com-storage-api
- baseURL: https://cloudforbots.com
  baseurl_source: declared
  description: The webhooks API from cloudforbots-com — 4 operation(s) for webhooks.
  name: cloudforbots-com Webhooks API
  slug: cloudforbots-com-webhooks-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/cloudforbots-com/capabilities/cloudforbots-com-capability-edges.yml
  title: cloudforbots-com Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudforbots-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudforbots-com/agentic-access/cloudforbots-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudforbots-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cloudforbots-com/rate-limits/cloudforbots-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudforbots-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudforbots-com/plans/cloudforbots-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudforbots-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/rules/cloudforbots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudforbots-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/vocabulary/cloudforbots-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudforbots-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudforbots-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/conventions/cloudforbots-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudforbots-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/conventions/cloudforbots-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudforbots-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudforbots-com/authentication/cloudforbots-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudforbots-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/lifecycle/cloudforbots-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudforbots-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/errors/cloudforbots-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudforbots-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudforbots-com/conformance/cloudforbots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudforbots-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudforbots-com/llms/cloudforbots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudforbots-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudforbots-com/mcp/cloudforbots-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudforbots-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudforbots-com/mcp/cloudforbots-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudforbots-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/cloudforbots-com/hosts/cloudforbots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudforbots-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudforbots-com/vendors/cloudforbots-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudforbots-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudforbots-com/packages/cloudforbots-com-packages.yml
  title: ''
  type: Packages
  url: packages/cloudforbots-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://cloudforbots.com/status
- group: build
  title: ''
  type: SDKs
  url: https://cloudforbots.com/sdk/cloudforbots.py
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudforbots.com/pricing.json
- group: auth
  href: https://artifacts.apis.io/cloudforbots-com/security/cloudforbots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudforbots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudforbots.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudforbots.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloudforbots.com/docs
created: '2026-10-29'
description: Cloud for Bots provides a platform that lets AI bots run heavy jobs, browse logged-in sessions, store data, manage secrets, queues, cron jobs, locks, webhooks, and hand off work to humans, all behind a single API key and MCP server. It offers sandboxes, logged-in browser sessions, storage, secrets, queues, cron, locks, webhooks and human handoff for AI bots, enabling developers to build, test, and deploy bot-powered applications quickly and securely. Free to start with a starter plan and paid tiers for higher usage.
image: https://cloudforbots.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at cloudforbots.com.
  name: cloudforbots-com MCP Server
  slug: cloudforbots-com-mcp-yml
modified: '2026-10-29'
name: cloudforbots-com
nav: Providers
network: true
overview: 'cloudforbots-com publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Agent Wake API, Approval Rules API, Audit API, and 15 more. Tagged areas include Company, Bot, Artificial Intelligence, Platform, and Sandbox.


  The cloudforbots-com catalog on APIs.io includes 1 Spectral governance ruleset.


  cloudforbots-com''s developer surface includes authentication, pricing, documentation, API reference, and 22 more developer resources.'
plans:
- name: cloudforbots-com Plans Pricing
  plan_count: 5
  slug: cloudforbots-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: cloudforbots-com Rate Limits
  slug: cloudforbots-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: cloudforbots-com API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: cloudforbots-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.09
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 51.4
    developer_ergonomics: 41.2
    discoverability: 80.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudforbots-com/cloudforbots-com-2026-11-03T124506.png
security:
- kind: authentication
  name: cloudforbots-com Authentication
  slug: cloudforbots-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cloudforbots-com Domain Security
  slug: cloudforbots-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: loop-breaker
  slug: cloudforbots-com-loop-breaker
  url: https://artifacts.apis.io/cloudforbots-com/skills/cloudforbots-com-loop-breaker.md
slug: cloudforbots-com
tags:
- Company
- Bot
- Artificial Intelligence
- Platform
- Sandbox
- MCP
- Cloud
website: https://cloudforbots.com/
---
