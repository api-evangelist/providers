---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-11-28'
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
  description: The X402 API from OceanAlt — 1 operation(s) for x402.
  name: OceanAlt X402 API
  slug: oceanalt-com-x402-api
artifact_total: 19
asyncapis:
- description: ''
  name: Oceanalt Com Webhooks
  slug: oceanalt-com-webhooks
common:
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
  url: https://oceanalt.com/zh/glossary/webhook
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
  url: https://oceanalt.com/zh/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://oceanalt.com/en/news
- group: docs
  title: ''
  type: APIReference
  url: https://oceanalt.com/zh/developers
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
created: '2026-11-19'
description: OceanAlt provides a compliance layer for AI agents to safely make payments by screening payee addresses and transaction risk before settlement. It offers a free, no‑signup API for address risk checks, tiered access for higher limits, and integrates identity, authorization, and AML checks to help agents decide whether a payment should proceed.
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
modified: '2026-11-19'
name: OceanAlt
nav: Providers
network: true
overview: 'OceanAlt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Free API, paid (mpp) API, paid (x402) API, and 1 more. Tagged areas include Compliance, Risk Screening, Investigations, and Developer Tools.


  The OceanAlt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OceanAlt''s developer surface includes authentication, sandbox, pricing, API reference, and 26 more developer resources.'
plans:
- name: OceanAlt Plans Pricing
  plan_count: 4
  slug: oceanalt-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: OceanAlt API Rules
  rule_count: 70
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 17
  slug: oceanalt-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 28.0
    discoverability: 78.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
slug: oceanalt-com
tags:
- Compliance
- Risk Screening
- Investigations
- Developer Tools
website: https://oceanalt.com/
---
