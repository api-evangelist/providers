---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TeleTraff public API for sending messages, managing accounts and modules.
  name: TeleTraff Public API
  slug: teletraff-public-api
- baseURL: /api/public/v1
  baseurl_source: declared
  description: 'TeleTraff public API. Authenticate with `Authorization: Bearer tg_sk_live_...` (Settings -> API & MCP). Every error is `{"error": {code, message, hint, docs_url, details}}`. Sending tempo is set only '
  name: TeleTraff Public API V1 API
  slug: teletraff-public-api-v1-api
artifact_total: 12
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teletraff.com/ru/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teletraff.com/ru/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/teletraff-com/plans/teletraff-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teletraff-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/rules/teletraff-com-rules.yml
  title: ''
  type: Spectral
  url: rules/teletraff-com-rules.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/json-ld/teletraff-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teletraff-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/teletraff-com/vocabulary/teletraff-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teletraff-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/data-model/teletraff-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teletraff-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/conventions/teletraff-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/teletraff-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/conventions/teletraff-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teletraff-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/errors/teletraff-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teletraff-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teletraff-com/conformance/teletraff-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teletraff-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teletraff-com/llms/teletraff-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teletraff-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/teletraff-com/well-known/teletraff-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teletraff-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teletraff-com/hosts/teletraff-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teletraff-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/teletraff-com/vendors/teletraff-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teletraff-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://teletraff.com/ru/security
- group: start
  title: ''
  type: Login
  url: https://teletraff.com/login
- group: auth
  href: https://artifacts.apis.io/teletraff-com/security/teletraff-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teletraff-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teletraff.com
- group: docs
  title: ''
  type: Documentation
  url: https://teletraff.com/en/telegram-tools
- group: docs
  title: ''
  type: APIReference
  url: https://teletraff.com/api/public/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://teletraff.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://teletraff.com/en/blog
created: '2026-12-10'
description: TeleTraff provides a web‑based panel for Telegram traffic automation, offering modules such as AI‑driven commenting, inviting, mailing, warm‑up, parsing and mass‑reaction tools. Users can manage multiple Telegram accounts, purchase proxies, and run campaigns with AI‑generated prompts. The service includes a pricing page, documentation, blog, and a public MCP endpoint for tool integration. It supports English, Russian and Ukrainian languages and offers a 3‑day free trial.
image: https://teletraff.com/identity/teletraff-social-card-v3.jpg
json_schemas:
- name: AccountInfo
  property_count: 16
  slug: teletraff-com-account-info
- name: ModuleInfo
  property_count: 12
  slug: teletraff-com-module-info
- name: PublicHuntCreateRequest
  property_count: 10
  slug: teletraff-com-public-hunt-create-request
- name: PublicLeadResponse
  property_count: 23
  slug: teletraff-com-public-lead-response
- name: PublicLeadWriteResponse
  property_count: 17
  slug: teletraff-com-public-lead-write-response
- name: PublicPaymentResponse
  property_count: 21
  slug: teletraff-com-public-payment-response
jsonld:
- class_count: 120
  name: Teletraff Com Context
  property_count: 357
  slug: teletraff-com-context
layout: provider
modified: '2026-12-10'
name: TeleTraff
nav: Providers
network: true
overview: 'TeleTraff publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API V1 API, and 1 more. Tagged areas include Telegram, Automation, Artificial Intelligence, Marketing, and Software-as-a-Service.


  The TeleTraff catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TeleTraff''s developer surface includes documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: TeleTraff Plans Pricing
  plan_count: 4
  slug: teletraff-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TeleTraff API Rules
  rule_count: 45
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 11
  slug: teletraff-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 42.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: domain-security
  name: TeleTraff Domain Security
  slug: teletraff-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: teletraff-com
tags:
- Telegram
- Automation
- Artificial Intelligence
- Marketing
- Software-as-a-Service
website: https://teletraff.com
---
