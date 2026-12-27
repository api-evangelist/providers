---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: OceanAlt Agentic Access
  operation_count: 55
  slug: oceanalt-com-agentic-access
  summary_line: 55 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://oceanalt.com
  baseurl_source: declared
  description: No API key, no signup. Fair-use rate limited.
  name: OceanAlt Free API
  slug: oceanalt-com-free-api
- baseURL: https://oceanalt.com
  baseurl_source: declared
  description: 'Pay-per-call over MPP (Machine Payments Protocol) on Tempo. Unpaid requests return 402 with a WWW-Authenticate: Payment challenge.'
  name: OceanAlt paid (mpp) API
  slug: oceanalt-com-paid-mpp-api
- baseURL: https://oceanalt.com
  baseurl_source: declared
  description: Pay-per-call over x402. Unpaid requests return 402 with a machine-readable quote.
  name: OceanAlt paid (x402) API
  slug: oceanalt-com-paid-x402-api
- baseURL: https://oceanalt.com
  baseurl_source: declared
  description: Prepaid x402 credit balance lookup for OceanAlt paid endpoints.
  name: OceanAlt X402 API
  slug: oceanalt-com-x402-api
artifact_total: 20
asyncapis:
- description: ''
  name: Oceanalt Com Webhooks
  slug: oceanalt-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/oceanalt-com/capabilities/oceanalt-com-capability-edges.yml
  title: OceanAlt Business Capability Map
  type: CapabilityMap
  url: capabilities/oceanalt-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/oceanalt-com/rate-limits/oceanalt-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oceanalt-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/oceanalt-com/integrations/oceanalt-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oceanalt-com-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oceanalt.com/en/developers
- group: agent
  href: https://artifacts.apis.io/oceanalt-com/agentic-access/oceanalt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oceanalt-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oceanalt-com/plans/oceanalt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oceanalt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/rules/oceanalt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oceanalt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/json-ld/oceanalt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oceanalt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/oceanalt-com/vocabulary/oceanalt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oceanalt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oceanalt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/asyncapi/oceanalt-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oceanalt-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/data-model/oceanalt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oceanalt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/conventions/oceanalt-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oceanalt-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/conventions/oceanalt-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oceanalt-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oceanalt-com/authentication/oceanalt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oceanalt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/errors/oceanalt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oceanalt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oceanalt-com/conformance/oceanalt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oceanalt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oceanalt-com/llms/oceanalt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oceanalt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oceanalt-com/mcp/oceanalt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oceanalt-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/oceanalt-com/well-known/oceanalt-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oceanalt-com-security.txt
- group: agent
  href: https://artifacts.apis.io/oceanalt-com/well-known/oceanalt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oceanalt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oceanalt-com/hosts/oceanalt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oceanalt-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://oceanalt.com/en/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oceanalt.com/en/terms
- group: auth
  title: ''
  type: Security
  url: https://oceanalt.com/en/security
- group: start
  title: ''
  type: Sandbox
  url: https://oceanalt.com/en/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oceanalt.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://oceanalt.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://oceanalt.com/en/news
- group: docs
  title: ''
  type: APIReference
  url: https://oceanalt.com/en/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OceanAlt
- group: auth
  href: https://artifacts.apis.io/oceanalt-com/security/oceanalt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oceanalt-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oceanalt-com/security/oceanalt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oceanalt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oceanalt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://oceanalt.com/en/api-docs
created: '2026-11-19'
description: OceanAlt checks a payment before an AI agent sends it. Given a payee address and network, it returns allow, review or decline, with reasons and a signed receipt. Checks include sanctions and scam signals, stablecoin issuer freezes and on-chain risk where supported. The free API needs no signup or API key; paid endpoints support x402 and MPP. Operated by OceanAlt Limited, it focuses on pre-payment risk screening and decisions for AI-agent and stablecoin payments over REST, MCP and pay-per-call interfaces.
image: https://oceanalt.com/en/opengraph-image-1yhjss?e99d058a66e95180
json_schemas:
- name: DecisionResult
  property_count: 55
  slug: oceanalt-com-decision-result
- name: EndpointResult
  property_count: 22
  slug: oceanalt-com-endpoint-result
- name: PaymentIntentV1
  property_count: 11
  slug: oceanalt-com-payment-intent-v1
- name: PaymentRequestResult
  property_count: 17
  slug: oceanalt-com-payment-request-result
- name: ScreenResult
  property_count: 30
  slug: oceanalt-com-screen-result
jsonld:
- class_count: 9
  name: Oceanalt Com Context
  property_count: 75
  slug: oceanalt-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at oceanalt.com.
  name: OceanAlt MCP Server
  slug: oceanalt-com-mcp-yml
modified: '2026-12-03'
name: OceanAlt
nav: Providers
network: true
overview: 'OceanAlt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Free API, paid (mpp) API, paid (x402) API, and 1 more. Tagged areas include Compliance, Risk Screening, Payments, AI Agents, and Developer Tools.


  The OceanAlt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OceanAlt''s developer surface includes authentication, sandbox, pricing, API reference, documentation, and 30 more developer resources.'
plans:
- name: OceanAlt Plans Pricing
  plan_count: 8
  slug: oceanalt-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: OceanAlt Rate Limits
  slug: oceanalt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: OceanAlt API Rules
  rule_count: 69
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 14
  slug: oceanalt-com-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 45.9
    discoverability: 86.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OceanAlt Authentication
  slug: oceanalt-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OceanAlt Domain Security
  slug: oceanalt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OceanAlt Vulnerability Disclosure
  slug: oceanalt-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: oceanalt-com-paid-decision-workflow
  slug: oceanalt-com-paid-decision-workflow
  url: https://artifacts.apis.io/oceanalt-com/skills/oceanalt-com-paid-decision-workflow.md
slug: oceanalt-com
tags:
- Compliance
- Risk Screening
- Payments
- AI Agents
- Developer Tools
website: https://oceanalt.com/
---
