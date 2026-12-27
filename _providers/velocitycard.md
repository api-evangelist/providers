---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: VelocityCard Agentic Access
  operation_count: 19
  slug: velocitycard-agentic-access
  summary_line: 19 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.velocitycard.io
  baseurl_source: declared
  description: 'The VelocityCard.io Card Issuing API issues virtual cards, reports distributor balances, returns card information, balance, CVV and status, and lists card transaction history by cursor or date range. '
  name: VelocityCard Card Issuing API
  slug: velocitycard-card-issuing-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/velocitycard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/velocitycard/overlays/velocitycard-card-issuing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/velocitycard-card-issuing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/velocitycard/rules/velocitycard-rules.yml
  title: ''
  type: Spectral
  url: rules/velocitycard-rules.yml
- group: design
  href: https://artifacts.apis.io/velocitycard/json-ld/velocitycard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/velocitycard-context.jsonld
- group: design
  href: https://artifacts.apis.io/velocitycard/vocabulary/velocitycard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/velocitycard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/velocitycard/data-model/velocitycard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/velocitycard-data-model.yml
- group: agent
  href: https://artifacts.apis.io/velocitycard/agentic-access/velocitycard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/velocitycard-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/velocitycard/conventions/velocitycard-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/velocitycard-conventions.yml
- group: design
  href: https://artifacts.apis.io/velocitycard/conventions/velocitycard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/velocitycard-conventions.yml
- group: start
  href: https://artifacts.apis.io/velocitycard/sandbox/velocitycard-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/velocitycard-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/velocitycard/authentication/velocitycard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/velocitycard-authentication.yml
- group: design
  href: https://artifacts.apis.io/velocitycard/errors/velocitycard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/velocitycard-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/velocitycard/plans/velocitycard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/velocitycard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/velocitycard/conformance/velocitycard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/velocitycard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/velocitycard/llms/velocitycard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velocitycard-llms.txt
- group: other
  href: https://artifacts.apis.io/velocitycard/hosts/velocitycard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/velocitycard-hosts.yml
- group: other
  href: https://artifacts.apis.io/velocitycard/vendors/velocitycard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/velocitycard-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.velocitycard.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.velocitycard.io/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.velocitycard.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.velocitycard.io/press
- group: company
  title: ''
  type: Blog
  url: https://www.velocitycard.io/blog
- group: auth
  href: https://artifacts.apis.io/velocitycard/security/velocitycard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velocitycard-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.velocitycard.io/card-issuing-pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.velocitycard.io/card-issuing-api
- group: company
  title: ''
  type: Website
  url: https://www.velocitycard.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.velocitycard.io/card-issuing-api
- group: commercial
  href: https://artifacts.apis.io/velocitycard/terms/velocitycard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/velocitycard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/velocitycard/privacy/velocitycard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/velocitycard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/velocitycard/eligibility/velocitycard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/velocitycard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/velocitycard/ai-preferences/velocitycard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/velocitycard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/velocitycard/data-license/velocitycard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/velocitycard-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.velocitycard.io/developers
created: '2026-10-11'
description: VelocityCard provides a card issuing platform and banking-as-a-service (BaaS) solutions for businesses, fintechs, and banks. It enables issuance of virtual and physical cards, spend controls, and real‑time transaction monitoring. The service emphasizes low cost, rapid program launch, and no asset minimums, targeting commercial card programs and digital payment infrastructure.
image: https://www.velocitycard.io/og/homepage.jpg
json_schemas:
- name: PostCardIssueRequest
  property_count: 3
  slug: velocitycard-post-card-issue-request
- name: PostCardTransferRequest
  property_count: 3
  slug: velocitycard-post-card-transfer-request
- name: PostCardTransferResponse
  property_count: 4
  slug: velocitycard-post-card-transfer-response
- name: PostV1AccountsRequest
  property_count: 6
  slug: velocitycard-post-v1-accounts-request
- name: PostV1AccountsResponse
  property_count: 5
  slug: velocitycard-post-v1-accounts-response
- name: PostV1CardsIssueRequest
  property_count: 6
  slug: velocitycard-post-v1-cards-issue-request
- name: PostV1CardsIssueResponse
  property_count: 3
  slug: velocitycard-post-v1-cards-issue-response
jsonld:
- class_count: 12
  name: Velocitycard Context
  property_count: 31
  slug: velocitycard-context
layout: provider
modified: '2026-12-03'
name: VelocityCard
nav: Providers
network: true
overview: 'VelocityCard publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Card Issuing API. Tagged areas include Card Issuing, Banking as a Service, Embedded Finance, Commercial Cards, and Payments.


  The VelocityCard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VelocityCard''s developer surface includes sandbox, authentication, signup flow, engineering blog, pricing, API reference, documentation, and 26 more developer resources.'
plans:
- name: VelocityCard Plans Pricing
  plan_count: 3
  slug: velocitycard-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: VelocityCard Rate Limits
  slug: velocitycard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: VelocityCard API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: velocitycard-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.81
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.4
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/velocitycard/velocitycard-2026-11-03T145646.png
security:
- kind: authentication
  name: VelocityCard Authentication
  slug: velocitycard-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VelocityCard Domain Security
  slug: velocitycard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: velocitycard-issue-virtual-card
  slug: velocitycard-issue-virtual-card
  url: https://artifacts.apis.io/velocitycard/skills/velocitycard-issue-virtual-card.md
- name: velocitycard-load-and-transfer-funds
  slug: velocitycard-load-and-transfer-funds
  url: https://artifacts.apis.io/velocitycard/skills/velocitycard-load-and-transfer-funds.md
slug: velocitycard
tags:
- Card Issuing
- Banking as a Service
- Embedded Finance
- Commercial Cards
- Payments
- Expense Management
website: https://www.velocitycard.io
---
