---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 80.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Eli Agentic Access
  operation_count: 21
  slug: hireeli-io-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 2
apis:
- baseURL: https://www.hireeli.io/api/partners/v1
  baseurl_source: declared
  description: Lets agencies and platforms add merchants, send each one a switch-on link, and hear about go-lives, agent visits and sales through signed, typed webhooks. Sandbox test keys and a simulate call exercis
  name: Eli Partner API
  slug: hireeli-io-partner-api
- baseURL: https://www.hireeli.io
  baseurl_source: declared
  description: 'The keyless, read-only surface of Eli Hub: the directory of listed stores, a question-in, offer-out ask address for each store, the index of store product feeds, and the item catalog as JSON Lines. Th'
  name: Eli Hub public API
  slug: hireeli-io-hub-api
- description: Keyless remote MCP server that lets an AI agent search offers across the stores listed with Eli, get a firm price worked out by the merchant's own rules, and hand the buyer the merchant's own checkout
  name: Eli Hub MCP
  slug: hireeli-io-hub-mcp
- description: 'Keyless remote MCP server for free, no-account checks of how AI agents treat a business: where ChatGPT and Claude send a buyer, who wins the sale instead, and where an agent gets stuck on the site.'
  name: Eli Free Agent Test MCP
  slug: hireeli-io-agent-test-mcp
artifact_total: 28
asyncapis:
- description: ''
  name: Hireeli Io Webhooks
  slug: hireeli-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/hireeli-io/rate-limits/hireeli-io-hub-mcp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hireeli-io-hub-mcp-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/hireeli-io/rate-limits/hireeli-io-hub-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hireeli-io-hub-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/hireeli-io/agentic-access/hireeli-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hireeli-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hireeli-io/rate-limits/hireeli-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hireeli-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/rules/hireeli-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hireeli-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/json-ld/hireeli-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hireeli-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hireeli-io/vocabulary/hireeli-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hireeli-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hireeli-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/asyncapi/hireeli-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hireeli-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/data-model/hireeli-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hireeli-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/components/hireeli-io-components.yml
  title: ''
  type: Components
  url: components/hireeli-io-components.yml
- group: operate
  href: https://artifacts.apis.io/hireeli-io/changelog/hireeli-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hireeli-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/conventions/hireeli-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hireeli-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/conventions/hireeli-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hireeli-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/hireeli-io/sandbox/hireeli-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hireeli-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hireeli-io/security/hireeli-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hireeli-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hireeli-io/authentication/hireeli-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hireeli-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/lifecycle/hireeli-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hireeli-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/errors/hireeli-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hireeli-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hireeli-io/conformance/hireeli-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hireeli-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/hireeli-io/overlays/hireeli-io-hub-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hireeli-io-hub-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hireeli-io/a2a/hireeli-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hireeli-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/hireeli-io/integrations/hireeli-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hireeli-io-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hireeli.io/developers
- group: auth
  href: https://artifacts.apis.io/hireeli-io/security/hireeli-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hireeli-io-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/hireeli-io/plans/hireeli-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hireeli-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hireeli-io/llms/hireeli-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hireeli-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hireeli-io/well-known/hireeli-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hireeli-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hireeli-io/hosts/hireeli-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hireeli-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hireeli-io/vendors/hireeli-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hireeli-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.hireeli.io/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hireeli.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.hireeli.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.hireeli.io/status
- group: auth
  title: ''
  type: Security
  url: https://www.hireeli.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hireeli.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hireeli.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.hireeli.io/press
- group: start
  title: ''
  type: Login
  url: https://www.hireeli.io/login
- group: auth
  href: https://artifacts.apis.io/hireeli-io/security/hireeli-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireeli-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hireeli.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hireeli.io/.well-known/agent-skills/index.json
- group: docs
  title: ''
  type: Documentation
  url: https://www.hireeli.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hireeli.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.hireeli.io/developers/partners/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hireeli.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://www.hireeli.io/signup
- group: other
  title: ''
  type: Subprocessors
  url: https://www.hireeli.io/trust
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.hireeli.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.hireeli.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.hireeli.io/trust
created: '2026-11-11'
description: Eli is the store network AI agents shop in. When ChatGPT or Claude shops for someone, it searches Eli, finds a shop's products and sends the buyer to the shop's own checkout. Shops connect free; Eli takes 5% only on sales through Eli.
image: https://www.hireeli.io/opengraph-image
json_schemas:
- name: BatchResult
  property_count: 6
  slug: hireeli-io-batch-result
- name: Merchant
  property_count: 15
  slug: hireeli-io-merchant
- name: Ping
  property_count: 8
  slug: hireeli-io-ping
- name: SimulateResult
  property_count: 3
  slug: hireeli-io-simulate-result
- name: SwitchOnLink
  property_count: 8
  slug: hireeli-io-switch-on-link
- name: WebhookEndpoint
  property_count: 10
  slug: hireeli-io-webhook-endpoint
jsonld:
- class_count: 18
  name: Hireeli Io Context
  property_count: 64
  slug: hireeli-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.hireeli.io over streamable HTTP; 4 tools listed.
  name: Eli MCP Server
  slug: eli-agent-hub
- description: Remote MCP server at www.hireeli.io over streamable HTTP; 8 tools listed.
  name: Eli MCP Server
  slug: eli-free-scan
modified: '2026-12-24'
name: Eli
nav: Providers
network: true
overview: 'Eli publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Partner API, Hub public API, and 2 more. Tagged areas include Agentic Commerce, Artificial Intelligence, E-Commerce, Shopping, and MCP.


  The Eli catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Eli''s developer surface includes changelog, sandbox, authentication, support, pricing, documentation, getting-started guide, and 44 more developer resources.'
plans:
- name: Eli Plans Pricing
  plan_count: 2
  slug: hireeli-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Eli Hub Api Rate Limits
  slug: hireeli-io-hub-api-rate-limits
- limit_count: 1
  name: Eli Hub Mcp Rate Limits
  slug: hireeli-io-hub-mcp-rate-limits
- limit_count: 4
  name: Eli Rate Limits
  slug: hireeli-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Eli API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 12
  slug: hireeli-io-rules
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.47
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.3
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 67.4
    discoverability: 86.7
    operational_transparency: 73.8
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hireeli-io/hireeli-io-2026-12-08T214735.png
security:
- kind: authentication
  name: Eli Authentication
  slug: hireeli-io-authentication
  summary_line: http/none · 1 scheme
- kind: domain-security
  name: Eli Domain Security
  slug: hireeli-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eli Vulnerability Disclosure
  slug: hireeli-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Eli Trust Center
  slug: hireeli-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: ask-a-store
  slug: hireeli-io-ask-a-store
  url: https://artifacts.apis.io/hireeli-io/skills/hireeli-io-ask-a-store.md
- name: eli-hub
  slug: hireeli-io-eli-hub
  url: https://artifacts.apis.io/hireeli-io/skills/hireeli-io-eli-hub.md
- name: onboard-a-merchant
  slug: hireeli-io-onboard-a-merchant
  url: https://artifacts.apis.io/hireeli-io/skills/hireeli-io-onboard-a-merchant.md
- name: test-partner-webhooks
  slug: hireeli-io-test-partner-webhooks
  url: https://artifacts.apis.io/hireeli-io/skills/hireeli-io-test-partner-webhooks.md
slug: hireeli-io
tags:
- Agentic Commerce
- Artificial Intelligence
- E-Commerce
- Shopping
- MCP
- Product Search
- Partners
website: https://hireeli.io/
---
