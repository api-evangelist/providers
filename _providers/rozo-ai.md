---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: ROZO Agentic Access
  operation_count: 16
  slug: rozo-ai-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 2
apis:
- baseURL: https://intentapiv4.rozo.ai/functions/v1/payment-api
  baseurl_source: declared
  description: What the calling app may fund.
  name: ROZO Discovery API
  slug: rozo-ai-discovery-api
- baseURL: https://intentapiv4.rozo.ai/functions/v1/payment-api
  baseurl_source: declared
  description: Payable orders, per-leg status and recovery.
  name: ROZO Orders API
  slug: rozo-ai-orders-api
- baseURL: https://intentapiv4.rozo.ai/functions/v1/payment-api
  baseurl_source: declared
  description: Optional proof of control of a Stellar address (API key apps only).
  name: ROZO Ownership API
  slug: rozo-ai-ownership-api
- baseURL: https://intentapiv4.rozo.ai/functions/v1/payment-api
  baseurl_source: declared
  description: Payment operations
  name: ROZO Payments API
  slug: rozo-ai-payments-api
- baseURL: https://intentapiv4.rozo.ai/functions/v1/payment-api
  baseurl_source: declared
  description: Read-only, frozen funding plans.
  name: ROZO Quotes API
  slug: rozo-ai-quotes-api
- baseURL: https://intentapiv4.rozo.ai/functions/v1/payment-api
  baseurl_source: declared
  description: User-signed Stellar onboarding transaction (keyless or API key).
  name: ROZO Stellar signing API
  slug: rozo-ai-stellar-signing-api
artifact_total: 17
asyncapis:
- description: ''
  name: Rozo Ai Webhooks
  slug: rozo-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rozo-ai/capabilities/rozo-ai-capability-edges.yml
  title: ROZO Business Capability Map
  type: CapabilityMap
  url: capabilities/rozo-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rozo-ai/agentic-access/rozo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rozo-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rozo-ai/plans/rozo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rozo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/rules/rozo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rozo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/json-ld/rozo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rozo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rozo-ai/vocabulary/rozo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rozo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rozo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/asyncapi/rozo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rozo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/data-model/rozo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rozo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/conventions/rozo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rozo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/conventions/rozo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rozo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rozo-ai/security/rozo-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rozo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rozo-ai/authentication/rozo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rozo-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/errors/rozo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rozo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rozo-ai/conformance/rozo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rozo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rozo-ai/llms/rozo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rozo-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/rozo-ai/well-known/rozo-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rozo-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/rozo-ai/well-known/rozo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rozo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rozo-ai/hosts/rozo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rozo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rozo-ai/vendors/rozo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rozo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.rozo.ai/contact/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://rescue.rozo.ai/help
- group: start
  title: ''
  type: SignUp
  url: https://partners.rozo.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.rozo.ai/contact/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rozoai
- group: company
  title: ''
  type: Blog
  url: https://checkout.rozo.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rozo.ai/integration/rozointentpay/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rozo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rozo.ai\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rozo.ai/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/rozo-ai/security/rozo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rozo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rozo-ai/security/rozo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rozo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rozo.ai/
created: '2026-11-24'
description: ROZO is a fintech platform that enables merchants and buyers to pay for AI services using stablecoins and other cryptocurrencies. It provides a Visa‑layer for stablecoins, allowing seamless cross‑chain payments, checkout integration via SDKs, and a marketplace of AI service providers. The platform supports multiple languages and wallets, offering tools for merchants to embed one‑tap crypto checkout and for developers to build payment agents. ROZO aims to promote economic freedom by simplifying crypto payments for AI applications.
image: https://rozo.ai/og-cover.png
json_schemas:
- name: CreatePaymentRequest
  property_count: 8
  slug: rozo-ai-create-payment-request
- name: PaymentResponse
  property_count: 18
  slug: rozo-ai-payment-response
jsonld:
- class_count: 36
  name: Rozo Ai Context
  property_count: 127
  slug: rozo-ai-context
layout: provider
modified: '2026-11-24'
name: ROZO
nav: Providers
network: true
overview: 'ROZO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Discovery API, Orders API, Ownership API, and 3 more. Tagged areas include Fintech, Crypto Payments, AI Marketplace, Stablecoins, and Payments Platform.


  The ROZO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ROZO''s developer surface includes authentication, support, signup flow, engineering blog, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: ROZO Plans Pricing
  plan_count: 1
  slug: rozo-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: ROZO API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 7
    warn: 1
  slug: rozo-ai-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ROZO Authentication
  slug: rozo-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ROZO Domain Security
  slug: rozo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ROZO Vulnerability Disclosure
  slug: rozo-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: payment
  slug: rozo-ai-payment
  url: https://artifacts.apis.io/rozo-ai/skills/rozo-ai-payment.md
slug: rozo-ai
tags:
- Fintech
- Crypto Payments
- AI Marketplace
- Stablecoins
- Payments Platform
website: https://rozo.ai/
---
