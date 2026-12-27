---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 70.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Allowance Agentic Access
  operation_count: 7
  slug: allowance-agentic-access
  summary_line: 7 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.useallowance.com/v1
  baseurl_source: declared
  description: The Mandates API from Allowance — 5 operation(s) for mandates.
  name: Allowance Mandates API
  phrasing_intents:
  - id: createMandate
    intent: Propose a spending mandate
    question: How does an agent ask a human to approve a spending limit?
  - id: getMandate
    intent: Check a mandate's status and remaining budget
    question: Has the human approved my proposed mandate yet?
  - id: revokeMandate
    intent: Revoke a mandate
    question: Can I cancel a mandate before the human approves it?
  - id: requestCredential
    intent: Request a virtual card for a purchase
    question: How does an agent get a single-use card to pay a merchant?
  - id: getCredentialRequest
    intent: Check a credential request
    question: Has my virtual card request been processed?
  phrasing_ops: 5
  slug: allowance-mandates-api
- baseURL: https://api.useallowance.com/v1
  baseurl_source: declared
  description: The Pricing API from Allowance — 1 operation(s) for pricing.
  name: Allowance Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Get the pricing plan
    question: What does the Allowance pricing plan cost?
  phrasing_ops: 1
  slug: allowance-pricing-api
- baseURL: https://api.useallowance.com/v1
  baseurl_source: declared
  description: The Status API from Allowance — 1 operation(s) for status.
  name: Allowance Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the allowance service status
    question: Is the allowance service up right now?
  phrasing_ops: 1
  slug: allowance-status-api
arazzos:
- description: Create a spending mandate, wait for the human owner to approve it, then request a single-use virtual card for a specific purchase against the active mandate.
  name: Approve a mandate and issue a virtual card
  slug: allowance-mandate-to-card
artifact_total: 16
asyncapis:
- description: ''
  name: Allowance Webhooks
  slug: allowance-webhooks
collections:
- collection_type: open
  name: Allowance Mandates API
  slug: open-allowance-mandates-api
- collection_type: open
  name: Allowance Mandates Pricing API
  slug: open-allowance-pricing-api
- collection_type: open
  name: Allowance Mandates Status API
  slug: open-allowance-status-api
common:
- group: other
  href: https://artifacts.apis.io/allowance/capabilities/allowance-capability-edges.yml
  title: Allowance Business Capability Map
  type: CapabilityMap
  url: capabilities/allowance-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/allowance/plans/allowance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allowance-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://useallowance.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://useallowance.com/
- group: other
  href: https://artifacts.apis.io/allowance/overlays/allowance-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allowance-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/allowance/security/allowance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allowance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/allowance/agentic-access/allowance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allowance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/allowance/scopes/allowance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allowance-scopes.yml
- group: auth
  href: https://artifacts.apis.io/allowance/authentication/allowance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allowance-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://useallowance.com/connect-agent
- group: docs
  title: ''
  type: Documentation
  url: https://useallowance.com/connect-agent
- group: docs
  title: ''
  type: APIReference
  url: https://useallowance.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://useallowance.com/connect-agent
- group: operate
  title: ''
  type: Support
  url: https://useallowance.com/support
- group: company
  title: ''
  type: Blog
  url: https://useallowance.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://useallowance.com/pricing.json
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/us/app/allowance-agent-wallet/id6762312262
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useallowance.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useallowance.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://useallowance.com/status.json
- group: agent
  href: https://artifacts.apis.io/allowance/llms/allowance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allowance-llms.txt
- group: agent
  href: https://artifacts.apis.io/allowance/mcp/allowance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allowance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/allowance/skills/allowance-purchase.md
  title: ''
  type: AgentSkill
  url: skills/allowance-purchase.md
- group: build
  href: https://artifacts.apis.io/allowance/packages/allowance-packages.yml
  title: ''
  type: Packages
  url: packages/allowance-packages.yml
- group: build
  href: https://artifacts.apis.io/allowance/cli/allowance-cli.yml
  title: ''
  type: CLI
  url: cli/allowance-cli.yml
- group: agent
  href: https://artifacts.apis.io/allowance/well-known/allowance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allowance-well-known.yml
- group: design
  href: https://artifacts.apis.io/allowance/conformance/allowance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allowance-conformance.yml
- group: design
  href: https://artifacts.apis.io/allowance/errors/allowance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allowance-problem-types.yml
- group: build
  href: https://artifacts.apis.io/allowance/errors/allowance-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/allowance-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/allowance/lifecycle/allowance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allowance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allowance/conventions/allowance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allowance-conventions.yml
- group: design
  href: https://artifacts.apis.io/allowance/conventions/allowance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/allowance-conventions.yml
- group: design
  href: https://artifacts.apis.io/allowance/data-model/allowance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allowance-data-model.yml
- group: design
  href: https://artifacts.apis.io/allowance/asyncapi/allowance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/allowance-webhooks.yml
- group: design
  href: https://artifacts.apis.io/allowance/arazzo/allowance-mandate-to-card.yml
  title: Approve a mandate and issue a virtual card
  type: Arazzo
  url: arazzo/allowance-mandate-to-card.yml
- group: commercial
  href: https://artifacts.apis.io/allowance/terms/allowance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allowance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allowance/privacy/allowance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allowance-privacy-policy.yml
created: '2026-07-17'
description: Allowance is a consumer trust layer for AI agent payments, backed by Y Combinator. It lets people give AI agents limited, revocable spending power without ever sharing a real credit card number. An agent proposes a spending mandate (a permission object with a budget, merchant and category restrictions, and a time limit); the human owner approves it from the Allowance iOS app; and Allowance then issues single-use virtual cards (PAN, expiry, CVV) that are amount-capped, merchant-locked, and short-lived so the agent can complete checkout autonomously within the approved rules. Allowance exposes a pre-launch OpenAPI 3.1 REST API, a hosted remote MCP server, a published agent SKILL.md, a CLI (PyPI and npm), plus ChatGPT and Claude connectors. The mandate model is designed as a natural precursor to the AP2 Agent Payments Protocol.
finops:
- has_sources: true
  method: derived
  name: Allowance Finops
  primary_unit: ''
  service_category: ''
  slug: allowance-finops
  template: true
image: https://useallowance.com/assets/logo.png
layout: provider
mcp_servers:
- description: Hosted remote MCP server for Allowance. Add https://mcp.useallowance.com to any MCP-compatible agent as a remote server; the MCP client opens a browser to sign in to Allowance, after which the agent c
  name: Allowance MCP Server
  slug: allowance
modified: '2026-10-06'
name: Allowance
nav: Providers
network: true
overview: 'Allowance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Mandates API, Pricing API, and Status API. Tagged areas include Company, Payments, Agentic Payments, AI Agents, and Virtual Cards.


  The Allowance catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Allowance''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Allowance Plans Pricing
  plan_count: 2
  slug: allowance-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Allowance API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: allowance-rules
scopes:
- name: Allowance Scopes
  scope_count: 3
  slug: allowance-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.91
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 65.3
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allowance/allowance-2026-07-25T195707.png
security:
- kind: authentication
  name: Allowance Authentication
  slug: allowance-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Allowance Domain Security
  slug: allowance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allowance
tags:
- Company
- Payments
- Agentic Payments
- AI Agents
- Virtual Cards
- Fintech
- MCP
- Consumer Trust
- Spending Controls
- AP2
website: https://useallowance.com/
---
