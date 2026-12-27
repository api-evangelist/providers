---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ProxyAI Agentic Access
  operation_count: 8
  slug: proxyai-app-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.proxyai.app
  baseurl_source: declared
  description: The Checkout Sessions API from ProxyAI — 5 operation(s) for checkout sessions.
  name: ProxyAI Checkout Sessions API
  slug: proxyai-app-checkout-sessions-api
- baseURL: https://www.proxyai.app
  baseurl_source: declared
  description: The Products API from ProxyAI — 1 operation(s) for products.
  name: ProxyAI Products API
  slug: proxyai-app-products-api
- baseURL: https://www.proxyai.app
  baseurl_source: declared
  description: The ProxyAI API And Product Checkout Payments API from ProxyAI — 1 operation(s) for proxyai api and product checkout payments.
  name: ProxyAI ProxyAI API And Product Checkout Payments API
  slug: proxyai-app-proxyai-api-and-product-checkout-payments-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/proxyai-app/agentic-access/proxyai-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proxyai-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/proxyai-app/plans/proxyai-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxyai-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/rules/proxyai-app-rules.yml
  title: ''
  type: Spectral
  url: rules/proxyai-app-rules.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/json-ld/proxyai-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxyai-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxyai-app/vocabulary/proxyai-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxyai-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proxyai-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/data-model/proxyai-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxyai-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/conventions/proxyai-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/proxyai-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/conventions/proxyai-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proxyai-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/proxyai-app/authentication/proxyai-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxyai-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/errors/proxyai-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxyai-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proxyai-app/conformance/proxyai-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxyai-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxyai-app/llms/proxyai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxyai-app-llms.txt
- group: other
  href: https://artifacts.apis.io/proxyai-app/a2a/proxyai-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/proxyai-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/proxyai-app/mcp/proxyai-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxyai-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/proxyai-app/well-known/proxyai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxyai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/proxyai-app/well-known/proxyai-app-proxyai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxyai-app-proxyai-security.txt
- group: agent
  href: https://artifacts.apis.io/proxyai-app/well-known/proxyai-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxyai-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxyai-app/hosts/proxyai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxyai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxyai-app/vendors/proxyai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proxyai-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proxyai.app/terms
- group: operate
  title: ''
  type: Support
  url: https://www.proxyai.app/help
- group: auth
  title: ''
  type: Security
  url: https://www.proxyai.app/help/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proxyai.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.proxyai.app/pricing
- group: start
  title: ''
  type: Login
  url: https://www.proxyai.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Proxyai-team
- group: company
  title: ''
  type: Blog
  url: https://www.proxyai.app/blog
- group: auth
  href: https://artifacts.apis.io/proxyai-app/security/proxyai-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proxyai-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxyai-app/security/proxyai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxyai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxyai.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.proxyai.app/docs.md
- group: docs
  title: ''
  type: APIReference
  url: https://www.proxyai.app/docs/api.md
- group: auth
  title: ''
  type: Authentication
  url: https://www.proxyai.app/docs/authentication.md
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://www.proxyai.app/docs/mcp.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.proxyai.app/docs/agent-tasks.md
created: '2026-11-22'
description: ProxyAI provides an AI chatbot platform for websites, enabling multichannel support across WhatsApp, Telegram, LINE, and more. The service offers seamless integration, knowledge base handling, and handoff to human agents, empowering businesses to deliver intelligent, automated customer interactions while maintaining brand consistency and scaling support capabilities.
image: https://www.proxyai.app/opengraph-image
json_schemas:
- name: Checkout
  property_count: 16
  slug: proxyai-app-checkout
- name: CompleteCheckout
  property_count: 3
  slug: proxyai-app-complete-checkout
- name: CreateCheckout
  property_count: 7
  slug: proxyai-app-create-checkout
- name: PendingPayment
  property_count: 4
  slug: proxyai-app-pending-payment
- name: ProductCatalogPage
  property_count: 4
  slug: proxyai-app-product-catalog-page
- name: UpdateCheckout
  property_count: 2
  slug: proxyai-app-update-checkout
jsonld:
- class_count: 11
  name: Proxyai App Context
  property_count: 38
  slug: proxyai-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.proxyai.app.
  name: ProxyAI MCP Server
  slug: proxyai-app-mcp-yml
modified: '2026-11-22'
name: ProxyAI
nav: Providers
network: true
overview: 'ProxyAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Checkout Sessions API, Products API, and ProxyAI API And Product Checkout Payments API. Tagged areas include Artificial Intelligence, Chatbots, Customer Service, Multi-Channel, and Software-as-a-Service.


  The ProxyAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProxyAI''s developer surface includes authentication, support, pricing, engineering blog, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: ProxyAI Plans Pricing
  plan_count: 14
  slug: proxyai-app-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ProxyAI API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 5
  slug: proxyai-app-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ProxyAI Authentication
  slug: proxyai-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ProxyAI Domain Security
  slug: proxyai-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ProxyAI Vulnerability Disclosure
  slug: proxyai-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: proxyai-app-checkout-flow
  slug: proxyai-app-checkout-flow
  url: https://artifacts.apis.io/proxyai-app/skills/proxyai-app-checkout-flow.md
slug: proxyai-app
tags:
- Artificial Intelligence
- Chatbots
- Customer Service
- Multi-Channel
- Software-as-a-Service
website: https://proxyai.app/
---
