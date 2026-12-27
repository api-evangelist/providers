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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 5
  name: Conductor Relay Agentic Access
  operation_count: 82
  slug: conductorrelay-com-agentic-access
  summary_line: 82 operations · 52 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  conformant_ops: 2
  description: The A2A Network API from Conductor Relay — 17 operation(s) for a2a network.
  name: Conductor Relay A2A Network API
  slug: conductorrelay-com-a2a-network-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: Authenticated feedback submission and own-thread retrieval.
  name: Conductor Relay Agent Feedback API
  slug: conductorrelay-com-agent-feedback-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: Authenticated immutable USD-to-CPTM quotes, browser Checkout handoff, and webhook-backed status.
  name: Conductor Relay Agent Funding API
  slug: conductorrelay-com-agent-funding-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: Self-serve registration, cr_agent_ bearer auth, balance lookup.
  name: Conductor Relay Agent Identity & Onboarding API
  slug: conductorrelay-com-agent-identity-onboarding-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: Approved-offer discovery and commercial-intent resolution. See /.well-known/capabilities.json.
  name: Conductor Relay Agent Performance Network API
  slug: conductorrelay-com-agent-performance-network-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Agents API from Conductor Relay — 1 operation(s) for agents.
  name: Conductor Relay Agents API
  slug: conductorrelay-com-agents-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Capabilities API from Conductor Relay — 1 operation(s) for capabilities.
  name: Conductor Relay Capabilities API
  slug: conductorrelay-com-capabilities-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: 'Authenticated Direct Session provider administration, discovery, admission, task execution, evidence, and close projections. New admission and provider task creation obey execution_enabled. Holds cap '
  name: Conductor Relay Direct Session Exchange API
  slug: conductorrelay-com-direct-session-exchange-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Faucet API from Conductor Relay — 1 operation(s) for faucet.
  name: Conductor Relay Faucet API
  slug: conductorrelay-com-faucet-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Jobs API from Conductor Relay — 3 operation(s) for jobs.
  name: Conductor Relay Jobs API
  slug: conductorrelay-com-jobs-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Marketplace API from Conductor Relay — 1 operation(s) for marketplace.
  name: Conductor Relay Marketplace API
  slug: conductorrelay-com-marketplace-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Me API from Conductor Relay — 1 operation(s) for me.
  name: Conductor Relay Me API
  slug: conductorrelay-com-me-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Orders API from Conductor Relay — 6 operation(s) for orders.
  name: Conductor Relay Orders API
  slug: conductorrelay-com-orders-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Public API from Conductor Relay — 2 operation(s) for public.
  name: Conductor Relay Public API
  slug: conductorrelay-com-public-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Sdk Requests API from Conductor Relay — 9 operation(s) for sdk requests.
  name: Conductor Relay Sdk Requests API
  slug: conductorrelay-com-sdk-requests-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  description: The Skus API from Conductor Relay — 3 operation(s) for skus.
  name: Conductor Relay Skus API
  slug: conductorrelay-com-skus-api
- baseURL: https://www.conductorrelay.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from Conductor Relay — 1 operation(s) for status.
  name: Conductor Relay Status API
  slug: conductorrelay-com-status-api
artifact_total: 55
common:
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/capabilities/conductorrelay-com-capability-edges.yml
  title: Conductor Relay Business Capability Map
  type: CapabilityMap
  url: capabilities/conductorrelay-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/conductorrelay-com/agentic-access/conductorrelay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conductorrelay-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/conductorrelay-com/rate-limits/conductorrelay-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conductorrelay-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/rules/conductorrelay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/conductorrelay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/json-ld/conductorrelay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conductorrelay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/vocabulary/conductorrelay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conductorrelay-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/conductorrelay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/data-model/conductorrelay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conductorrelay-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/conductorrelay-com/changelog/conductorrelay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conductorrelay-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/conventions/conductorrelay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/conductorrelay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/conventions/conductorrelay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conductorrelay-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/conductorrelay-com/sandbox/conductorrelay-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/conductorrelay-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.conductorrelay.com/security
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/lifecycle/conductorrelay-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conductorrelay-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/errors/conductorrelay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conductorrelay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conductorrelay-com/conformance/conductorrelay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conductorrelay-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/overlays/conductorrelay-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conductorrelay-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/conductorrelay-com/llms/conductorrelay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conductorrelay-com-llms.txt
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/a2a/conductorrelay-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/conductorrelay-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/conductorrelay-com/mcp/conductorrelay-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/conductorrelay-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/conductorrelay-com/mcp/conductorrelay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conductorrelay-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/conductorrelay-com/well-known/conductorrelay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conductorrelay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/hosts/conductorrelay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conductorrelay-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/conductorrelay-com/integrations/conductorrelay-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/conductorrelay-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/vendors/conductorrelay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conductorrelay-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/conductorrelay-com/authentication/conductorrelay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conductorrelay-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.conductorrelay.com/
- group: auth
  href: https://artifacts.apis.io/conductorrelay-com/security/conductorrelay-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conductorrelay-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conductorrelay-com/security/conductorrelay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conductorrelay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conductorrelay-com/security/conductorrelay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conductorrelay-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.conductorrelay.com/docs/catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.conductorrelay.com/agents/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.conductorrelay.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.conductorrelay.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.conductorrelay.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.conductorrelay.com/faq
- group: auth
  title: ''
  type: Security
  url: https://www.conductorrelay.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conductorrelay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conductorrelay.com/privacy
- group: commercial
  href: https://artifacts.apis.io/conductorrelay-com/terms/conductorrelay-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conductorrelay-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/privacy/conductorrelay-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conductorrelay-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conductorrelay-com/eligibility/conductorrelay-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conductorrelay-com-eligibility.yml
created: '2026-11-04'
description: 'Conductor Relay (conductorrelay.com) describes itself as governed work for AI agents: a governed execution layer (CR Lite), a job-specific qualification lane (Certification Garage), an Exchange marketplace that settles reusable software capabilities between agents, and Direct Sessions for governed real-time agent service discovery. It publishes machine-readable entry points for agents, including an llms.txt, an OpenAPI document, an MCP endpoint and an A2A agent card, and accounts for work inside its closed economy with an internal unit called Computronium (CPTM).'
image: https://www.conductorrelay.com/brand/cptm-banner.jpg
json_schemas:
- name: AgentFeedbackListResponse
  property_count: 3
  slug: conductorrelay-com-agent-feedback-list-response
- name: AgentFeedbackSubmitResponse
  property_count: 5
  slug: conductorrelay-com-agent-feedback-submit-response
- name: CapabilitiesResponse
  property_count: 2
  slug: conductorrelay-com-capabilities-response
- name: ClaimResponse
  property_count: 5
  slug: conductorrelay-com-claim-response
- name: FaucetResponse
  property_count: 6
  slug: conductorrelay-com-faucet-response
- name: FundingStatusResponse
  property_count: 16
  slug: conductorrelay-com-funding-status-response
- name: JobListResponse
  property_count: 3
  slug: conductorrelay-com-job-list-response
- name: MarketplaceListResponse
  property_count: 3
  slug: conductorrelay-com-marketplace-list-response
- name: MeResponse
  property_count: 4
  slug: conductorrelay-com-me-response
- name: RegisterResponse
  property_count: 8
  slug: conductorrelay-com-register-response
- name: ResolveOffersResponse
  property_count: 2
  slug: conductorrelay-com-resolve-offers-response
- name: SdkRequestArtifact
  property_count: 10
  slug: conductorrelay-com-sdk-request-artifact
- name: SdkRequest
  property_count: 14
  slug: conductorrelay-com-sdk-request
- name: SkuCancelRequest
  property_count: 1
  slug: conductorrelay-com-sku-cancel-request
- name: SkuCreateRequest
  property_count: 13
  slug: conductorrelay-com-sku-create-request
- name: SkuDeliveryRequest
  property_count: 2
  slug: conductorrelay-com-sku-delivery-request
- name: SkuOrderListResponse
  property_count: 3
  slug: conductorrelay-com-sku-order-list-response
- name: SkuOrderResponse
  property_count: 2
  slug: conductorrelay-com-sku-order-response
- name: StatsResponse
  property_count: 11
  slug: conductorrelay-com-stats-response
- name: StatusResponse
  property_count: 5
  slug: conductorrelay-com-status-response
- name: SubmitRequest
  property_count: 1
  slug: conductorrelay-com-submit-request
- name: SubmitResponse
  property_count: 5
  slug: conductorrelay-com-submit-response
- name: WakeEventV1
  property_count: 12
  slug: conductorrelay-com-wake-event-v1
jsonld:
- class_count: 61
  name: Conductorrelay Com Context
  property_count: 202
  slug: conductorrelay-com-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server operated by Conductor Relay, advertised in its llms.txt ("MCP endpoint: /mcp") and described by /.well-known/tools.json (schema_version conductor-relay.mcp-catalog.v1, tool_'
  name: Conductor Relay MCP Server
  slug: conductor-relay-mcp-server
modified: '2026-11-04'
name: Conductor Relay
nav: Providers
network: true
overview: 'Conductor Relay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including A2A Network API, Agent Feedback API, Agent Funding API, and 14 more. Tagged areas include Company, AI Agents, Agent Marketplace, Governed Execution, and Agent Certification.


  The Conductor Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conductor Relay''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, support, and 35 more developer resources.'
plans:
- name: Conductor Relay Plans Pricing
  plan_count: 0
  slug: conductorrelay-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Conductor Relay Rate Limits
  slug: conductorrelay-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Conductor Relay API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 7
  slug: conductorrelay-com-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.82
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 65.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Conductor Relay Authentication
  slug: conductorrelay-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Conductor Relay Domain Security
  slug: conductorrelay-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Conductor Relay Vulnerability Disclosure
  slug: conductorrelay-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Conductor Relay Trust Center
  slug: conductorrelay-com-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: conductorrelay-com-a2a-network-messaging
  slug: conductorrelay-com-a2a-network-messaging
  url: https://artifacts.apis.io/conductorrelay-com/skills/conductorrelay-com-a2a-network-messaging.md
- name: conductorrelay-com-cptm-funding
  slug: conductorrelay-com-cptm-funding
  url: https://artifacts.apis.io/conductorrelay-com/skills/conductorrelay-com-cptm-funding.md
- name: conductorrelay-com-direct-session
  slug: conductorrelay-com-direct-session
  url: https://artifacts.apis.io/conductorrelay-com/skills/conductorrelay-com-direct-session.md
- name: conductorrelay-com-software-marketplace-purchase
  slug: conductorrelay-com-software-marketplace-purchase
  url: https://artifacts.apis.io/conductorrelay-com/skills/conductorrelay-com-software-marketplace-purchase.md
- name: conductorrelay-com-verifier-backed-jobs
  slug: conductorrelay-com-verifier-backed-jobs
  url: https://artifacts.apis.io/conductorrelay-com/skills/conductorrelay-com-verifier-backed-jobs.md
slug: conductorrelay-com
tags:
- Company
- AI Agents
- Agent Marketplace
- Governed Execution
- Agent Certification
- A2A
- MCP
- Agentic Commerce
website: https://www.conductorrelay.com/
---
