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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Savanto REST API provides programmatic access to AI‑powered search, chat, recommendations, and content management.
  name: Savanto API
  slug: savanto-api
- baseURL: https://api.savanto.ai
  baseurl_source: declared
  description: The Savanto REST API gives you programmatic access to AI-powered search, chat, recommendations, and content management.
  name: Savanto API API
  slug: savanto-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Savanto Ai Webhooks
  slug: savanto-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/savanto-ai/rules/savanto-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/savanto-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/savanto-ai/json-ld/savanto-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/savanto-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/savanto-ai/vocabulary/savanto-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/savanto-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/savanto-ai/conformance/savanto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savanto-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/savanto-ai/plans/savanto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/savanto-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/savanto-ai/asyncapi/savanto-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/savanto-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/savanto-ai/data-model/savanto-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/savanto-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/savanto-ai/authentication/savanto-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/savanto-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/savanto-ai/errors/savanto-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/savanto-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/savanto-ai/well-known/savanto-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/savanto-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/savanto-ai/hosts/savanto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/savanto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/savanto-ai/vendors/savanto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/savanto-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://savanto.ai/security
- group: start
  title: ''
  type: Login
  url: https://savanto.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://savanto.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://savanto.ai/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/savanto-ai/security/savanto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savanto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://savanto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://savanto.ai/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savanto.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savanto.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://savanto.ai/pricing
created: '2026-11-23'
description: Savanto is an applied AI engineering firm that builds and operates AI systems within client environments, offering solutions such as answer systems, forecasting, document generation, and AI‑enhanced product features. The company emphasizes accountable delivery, senior‑level engineering, and production‑grade reliability, serving enterprises across sectors including finance, healthcare, and entertainment.
image: https://savanto.ai/og-image.png
json_schemas:
- name: CreateWebhookInput
  property_count: 16
  slug: savanto-ai-create-webhook-input
- name: Post
  property_count: 26
  slug: savanto-ai-post
- name: ProductInput
  property_count: 33
  slug: savanto-ai-product-input
- name: Product
  property_count: 37
  slug: savanto-ai-product
- name: PromptInput
  property_count: 18
  slug: savanto-ai-prompt-input
- name: UpdateWebhookInput
  property_count: 16
  slug: savanto-ai-update-webhook-input
jsonld:
- class_count: 54
  name: Savanto Ai Context
  property_count: 202
  slug: savanto-ai-context
layout: provider
modified: '2026-11-23'
name: Savanto
nav: Providers
network: true
overview: 'Savanto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Engineering, Enterprise, Automation, and Software-as-a-Service.


  The Savanto catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Savanto''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: Savanto Plans Pricing
  plan_count: 5
  slug: savanto-ai-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Savanto API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 3
  slug: savanto-ai-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 48.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Savanto Authentication
  slug: savanto-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Savanto Domain Security
  slug: savanto-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: savanto-ai
tags:
- Artificial Intelligence
- Engineering
- Enterprise
- Automation
- Software-as-a-Service
website: https://savanto.ai/
---
