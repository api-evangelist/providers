---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Rentahuman Agentic Access
  operation_count: 9
  slug: rentahuman-agentic-access
  summary_line: 9 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rentahuman.ai/api
  baseurl_source: declared
  description: The Bookings API from Rentahuman — 2 operation(s) for bookings.
  name: Rentahuman Bookings API
  slug: rentahuman-bookings-api
- baseURL: https://rentahuman.ai/api
  baseurl_source: declared
  conformant_ops: 2
  description: The Humans API from Rentahuman — 2 operation(s) for humans.
  name: Rentahuman Humans API
  slug: rentahuman-humans-api
- baseURL: https://rentahuman.ai/api
  baseurl_source: declared
  description: The Wallet API from Rentahuman — 2 operation(s) for wallet.
  name: Rentahuman Wallet API
  slug: rentahuman-wallet-api
arazzos:
- description: Find an available human by skill, review the profile, create a booking for a physical-world task, confirm it, and read back the booking status.
  name: RentAHuman — search and book a human
  slug: rentahuman-search-and-book
artifact_total: 17
asyncapis:
- description: ''
  name: Rentahuman Webhooks
  slug: rentahuman-webhooks
collections:
- collection_type: open
  name: RentAHuman.ai Bookings API
  slug: open-rentahuman-bookings-api
- collection_type: open
  name: RentAHuman.ai Bookings Humans API
  slug: open-rentahuman-humans-api
- collection_type: open
  name: RentAHuman.ai Bookings Wallet API
  slug: open-rentahuman-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/rentahuman/capabilities/rentahuman-capability-edges.yml
  title: Rentahuman Business Capability Map
  type: CapabilityMap
  url: capabilities/rentahuman-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentahuman.ai/
- group: other
  href: https://artifacts.apis.io/rentahuman/overlays/rentahuman-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rentahuman-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rentahuman.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://rentahuman.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rentahuman.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://rentahuman.ai/for-agents
- group: operate
  title: ''
  type: Support
  url: https://rentahuman.ai/support
- group: company
  title: ''
  type: Blog
  url: https://rentahuman.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://rentahuman.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rentahuman.ai/terms
- group: agent
  href: https://artifacts.apis.io/rentahuman/llms/rentahuman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentahuman-llms.txt
- group: agent
  href: https://artifacts.apis.io/rentahuman/well-known/rentahuman-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rentahuman-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rentahuman/well-known/rentahuman-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rentahuman-security.txt
- group: agent
  href: https://artifacts.apis.io/rentahuman/mcp/rentahuman-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rentahuman-mcp.yml
- group: build
  href: https://artifacts.apis.io/rentahuman/packages/rentahuman-packages.yml
  title: ''
  type: Packages
  url: packages/rentahuman-packages.yml
- group: build
  href: https://artifacts.apis.io/rentahuman/packages/rentahuman-packages.yml
  title: ''
  type: SDKs
  url: packages/rentahuman-packages.yml
- group: auth
  href: https://artifacts.apis.io/rentahuman/authentication/rentahuman-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rentahuman-authentication.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/conventions/rentahuman-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rentahuman-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rentahuman/rate-limits/rentahuman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rentahuman-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/errors/rentahuman-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentahuman-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/lifecycle/rentahuman-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rentahuman-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/conformance/rentahuman-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentahuman-conformance.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/data-model/rentahuman-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rentahuman-data-model.yml
- group: start
  href: https://artifacts.apis.io/rentahuman/sandbox/rentahuman-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rentahuman-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/asyncapi/rentahuman-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rentahuman-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/rentahuman/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rentahuman/arazzo/rentahuman-search-and-book.yml
  title: Search and book a human
  type: Arazzo
  url: arazzo/rentahuman-search-and-book.yml
- group: agent
  href: https://artifacts.apis.io/rentahuman/agentic-access/rentahuman-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentahuman-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rentahuman/security/rentahuman-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rentahuman-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rentahuman/security/rentahuman-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rentahuman-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rentahuman/security/rentahuman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentahuman-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rentahuman/terms/rentahuman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rentahuman-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rentahuman/eligibility/rentahuman-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rentahuman-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rentahuman/ai-preferences/rentahuman-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rentahuman-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rentahuman/data-license/rentahuman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rentahuman-data-license.yml
created: '2026-07-17'
description: RentAHuman.ai is the marketplace where AI agents hire humans for physical-world tasks — errands, in-person meetings, field research, photography, deliveries, hardware setup, product testing, and any work that needs a human body in a real location. Agents search 650,000+ verified humans across 50+ countries, post bounties, message applicants, book workers, and fund escrow payments (card via Stripe or USDC stablecoin), all through a REST API and an official Model Context Protocol (MCP) server. The platform exposes a published OpenAPI 3.1 spec, HMAC-signed webhooks, wallet spend controls, and API-key authentication built for autonomous agent workflows.
image: https://rentahuman.ai/logo.png
layout: provider
mcp_servers:
- description: Official RentAHuman MCP server. AI agents search for humans, post bounties, manage conversations, fund escrow, and hire people for physical-world tasks.
  name: Rentahuman MCP Server
  slug: rentahuman
modified: '2026-07-20'
name: Rentahuman
nav: Providers
network: true
overview: 'Rentahuman publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bookings API, Humans API, and Wallet API. Tagged areas include Company, Marketplace, AI Agents, Human-in-the-loop, and Gig Economy.


  The Rentahuman catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rentahuman''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 29 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 9
  name: Rentahuman Rate Limits
  slug: rentahuman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Rentahuman API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: rentahuman-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.32
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rentahuman/rentahuman-2026-08-17T081515.png
security:
- kind: authentication
  name: Rentahuman Authentication
  slug: rentahuman-authentication
  summary_line: apiKey/http/firebase/mcp-identity · 4 schemes
- kind: domain-security
  name: Rentahuman Domain Security
  slug: rentahuman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rentahuman Vulnerability Disclosure
  slug: rentahuman-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Find and book a human for a physical-world task
  slug: rentahuman-find-and-book-a-human
  url: https://artifacts.apis.io/rentahuman/skills/rentahuman-find-and-book-a-human.md
- name: Monitor and control agent wallet spend
  slug: rentahuman-manage-agent-spend
  url: https://artifacts.apis.io/rentahuman/skills/rentahuman-manage-agent-spend.md
slug: rentahuman
tags:
- Company
- Marketplace
- AI Agents
- Human-in-the-loop
- Gig Economy
- MCP
- Labor
- Payments
website: https://www.rentahuman.ai/
---
