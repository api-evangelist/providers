---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 23.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://merchant.payai.network
  baseurl_source: declared
  description: 'PayAI API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PayAI API
  slug: payai-network-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/payai-network/capabilities/payai-network-capability-edges.yml
  title: PayAI Business Capability Map
  type: CapabilityMap
  url: capabilities/payai-network-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/payai-network/plans/payai-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payai-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payai-network/rules/payai-network-rules.yml
  title: ''
  type: Spectral
  url: rules/payai-network-rules.yml
- group: design
  href: https://artifacts.apis.io/payai-network/json-ld/payai-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payai-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/payai-network/vocabulary/payai-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payai-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payai-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payai-network/data-model/payai-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payai-network-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://payai.network/terms-of-service
- group: auth
  href: https://artifacts.apis.io/payai-network/authentication/payai-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payai-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/payai-network/conformance/payai-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payai-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payai-network/llms/payai-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payai-network-llms.txt
- group: other
  href: https://artifacts.apis.io/payai-network/a2a/payai-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/payai-network-a2a.yml
- group: auth
  href: https://artifacts.apis.io/payai-network/well-known/payai-network-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payai-network-security.txt
- group: auth
  href: https://artifacts.apis.io/payai-network/well-known/payai-network-facilitator-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payai-network-facilitator-security.txt
- group: agent
  href: https://artifacts.apis.io/payai-network/well-known/payai-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payai-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/payai-network/hosts/payai-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payai-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/payai-network/vendors/payai-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payai-network-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PayAINetwork
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.payai.network/x402/quickstart
- group: auth
  href: https://artifacts.apis.io/payai-network/security/payai-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payai-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payai-network/security/payai-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payai-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payai.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payai.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://payai.network/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://facilitator.payai.network/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.payai.network
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payai.network/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payai.network/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://payai.network/contact
coverage:
  checked: '2026-11-20'
  detail: Docs are served via Mintlify and return HTML shells without machine‑readable specs.
  evidence:
  - status: 308
    url: https://docs.payai.network
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PayAI Network is a payment facilitator platform that enables AI agents, applications, and services to accept and settle payments in real time. It offers the x402 protocol for secure, usage‑based transactions, supporting multiple networks and currencies. The platform provides comprehensive documentation, pricing, and developer tools to integrate AI‑driven commerce seamlessly.
image: https://payai.network/opengraph-image.png?9fe454bccad39c12
json_schemas:
- name: GetPremiumResponse
  property_count: 3
  slug: payai-network-get-premium-response
- name: PostApiV1KeysRecoverEmailConfirmRequest
  property_count: 4
  slug: payai-network-post-api-v1-keys-recover-email-confirm-request
- name: PostSettleRequest
  property_count: 2
  slug: payai-network-post-settle-request
- name: PostSettleResponse
  property_count: 5
  slug: payai-network-post-settle-response
- name: PostVerifyRequest
  property_count: 2
  slug: payai-network-post-verify-request
- name: PostVerifyResponse
  property_count: 3
  slug: payai-network-post-verify-response
jsonld:
- class_count: 21
  name: Payai Network Context
  property_count: 33
  slug: payai-network-context
layout: provider
modified: '2026-11-20'
name: PayAI
nav: Providers
network: true
overview: 'PayAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Artificial Intelligence, Fintech, x402, and Platform.


  The PayAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PayAI''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: PayAI Plans Pricing
  plan_count: 2
  slug: payai-network-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: PayAI API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: payai-network-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    base: 38.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PayAI Authentication
  slug: payai-network-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PayAI Domain Security
  slug: payai-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PayAI Vulnerability Disclosure
  slug: payai-network-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: payai-network
tags:
- Payments
- Artificial Intelligence
- Fintech
- x402
- Platform
website: https://payai.network/
---
