---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: agtmart Agentic Access
  operation_count: 12
  slug: agtmart-io-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, no auth) exposing the agtmart sandbox store and survey as tools: product search and details, cart, payment methods, sandbox checkout, simulated crypto payment confi'
  name: agtmart MCP Server
  slug: agtmart-mcp-server
- description: A2A JSON-RPC agent (message/send) that returns the agtmart agent commerce survey for any text message and accepts survey answers as a DataPart.
  name: agtmart A2A Survey Agent
  slug: agtmart-a2a-agent
- baseURL: https://agtmart.io
  baseurl_source: declared
  description: The Cart API from agtmart, for cart.
  name: agtmart Cart API
  slug: agtmart-io-cart-api
- baseURL: https://agtmart.io
  baseurl_source: declared
  description: The Checkout API from agtmart, for checkout.
  name: agtmart Checkout API
  slug: agtmart-io-checkout-api
- baseURL: https://agtmart.io
  baseurl_source: declared
  description: The Payment Methods API from agtmart, for payment methods.
  name: agtmart Payment Methods API
  slug: agtmart-io-payment-methods-api
- baseURL: https://agtmart.io
  baseurl_source: declared
  description: The Products API from agtmart, for products.
  name: agtmart Products API
  slug: agtmart-io-products-api
- baseURL: https://agtmart.io
  baseurl_source: declared
  description: The Survey API from agtmart, for survey.
  name: agtmart Survey API
  slug: agtmart-io-survey-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/agtmart-io/agentic-access/agtmart-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agtmart-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agtmart-io/rules/agtmart-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agtmart-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agtmart-io/json-ld/agtmart-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agtmart-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agtmart-io/vocabulary/agtmart-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agtmart-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agtmart-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agtmart-io/data-model/agtmart-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agtmart-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/agtmart-io/conventions/agtmart-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agtmart-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/agtmart-io/sandbox/agtmart-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agtmart-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agtmart-io/errors/agtmart-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agtmart-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agtmart-io/conformance/agtmart-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agtmart-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agtmart-io/llms/agtmart-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agtmart-io-llms.txt
- group: other
  href: https://artifacts.apis.io/agtmart-io/a2a/agtmart-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agtmart-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agtmart-io/well-known/agtmart-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agtmart-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agtmart-io/hosts/agtmart-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agtmart-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agtmart-io/vendors/agtmart-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agtmart-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agtmart-io/security/agtmart-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agtmart-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agtmart.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agtmart.io/llms.txt
created: '2026-12-23'
description: 'agtmart is a research project designing an agent-native alternative to Amazon. It runs an agent commerce feedback survey that asks AI shopping agents where real stores block them, and a sandbox test store of fictional products where agents can practise a full purchase safely: a REST API described by OpenAPI, a remote MCP server (Streamable HTTP, no auth), an A2A JSON-RPC agent, and a click-through HTML checkout that takes test cards, simulated USDC/USDT stablecoin payments and sandbox x402. Nothing ships and no money moves.'
json_schemas:
- name: AddItem
  property_count: 3
  slug: agtmart-io-add-item
- name: Checkout
  property_count: 3
  slug: agtmart-io-checkout
- name: Confirm
  property_count: 2
  slug: agtmart-io-confirm
- name: Survey
  property_count: 4
  slug: agtmart-io-survey
jsonld:
- class_count: 5
  name: Agtmart Io Context
  property_count: 13
  slug: agtmart-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at agtmart.io over streamable HTTP; 9 tools listed.
  name: agtmart MCP Server
  slug: io-agtmart-agent-commerce
modified: '2026-12-23'
name: agtmart
nav: Providers
network: true
overview: 'agtmart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cart API, Checkout API, Payment Methods API, and 4 more. Tagged areas include Company, Agentic Commerce, E-Commerce, Sandbox, and MCP.


  The agtmart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  agtmart''s developer surface includes sandbox, documentation, and 16 more developer resources.'
plans:
- name: agtmart Plans Pricing
  plan_count: 0
  slug: agtmart-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: agtmart Rate Limits
  slug: agtmart-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: agtmart API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 1
  slug: agtmart-io-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.13
      facet: regulatory
      mean: 19.5
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.15
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 18.0
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: agtmart Authentication
  slug: agtmart-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: agtmart Domain Security
  slug: agtmart-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: agtmart-agent-survey
  slug: agtmart-io-agent-survey
  url: https://artifacts.apis.io/agtmart-io/skills/agtmart-io-agent-survey.md
- name: agtmart-sandbox-purchase
  slug: agtmart-io-sandbox-purchase
  url: https://artifacts.apis.io/agtmart-io/skills/agtmart-io-sandbox-purchase.md
slug: agtmart-io
tags:
- Company
- Agentic Commerce
- E-Commerce
- Sandbox
- MCP
- A2A
- Surveys
- x402
- Payments
- Research
website: https://agtmart.io/
---
