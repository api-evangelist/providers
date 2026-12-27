---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for FloGPT platform providing access to chat, voice agents and CRM features.
  name: FloGPT GraphQL API
  slug: flogpt-graphql-api
- description: 'FloGPT API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FloGPT API
  slug: flogpt-com-api
artifact_total: 9
asyncapis:
- description: ''
  name: Flogpt Com Webhooks
  slug: flogpt-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/flogpt-com/plans/flogpt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flogpt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flogpt-com/rules/flogpt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flogpt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flogpt-com/json-ld/flogpt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flogpt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flogpt-com/vocabulary/flogpt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flogpt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flogpt-com/asyncapi/flogpt-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flogpt-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flogpt-com/data-model/flogpt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flogpt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/flogpt-com/conformance/flogpt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flogpt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flogpt-com/llms/flogpt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flogpt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flogpt-com/well-known/flogpt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flogpt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flogpt-com/hosts/flogpt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flogpt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flogpt-com/vendors/flogpt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flogpt-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://flogpt.com/support/mews-integration
- group: start
  title: ''
  type: Login
  url: https://flogpt.com/login
- group: company
  title: ''
  type: Blog
  url: https://flogpt.com/blog/how-to-set-up-ai-voice-agent-inbound-calls
- group: start
  title: ''
  type: GettingStarted
  url: https://flogpt.com/docs/get-started/setup
- group: auth
  href: https://artifacts.apis.io/flogpt-com/security/flogpt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flogpt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flogpt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flogpt.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://flogpt.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flogpt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flogpt.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.flogpt.com/graphql
  - status: null
    url: https://flogpt.com/graphql
  - status: 401
    url: https://api.flogpt.com/mcp
  - status: 200
    url: https://flogpt.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FloGPT is an AI Chat & Voice Agents platform with a built‑in AI CRM. It lets you embed an AI chat widget on any website, run AI phone agents 24/7, and unify chat, voice, email, SMS, WhatsApp, Instagram and Facebook into one inbox, all grounded in your own knowledge base. The platform offers omnichannel support, workflow automation, and a customizable AI knowledge base for businesses seeking intelligent customer engagement. It also provides analytics, customizable workflows, and seamless integration with popular CRMs and e‑commerce platforms, empowering businesses to deliver personalized, AI‑driven customer experiences at scale.
image: https://flogpt.com/images/og-default.jpg
json_schemas:
- name: PostKnowledgeCrawlRequest
  property_count: 4
  slug: flogpt-com-post-knowledge-crawl-request
- name: PostTriggersOutboundRequest
  property_count: 9
  slug: flogpt-com-post-triggers-outbound-request
jsonld:
- class_count: 2
  name: Flogpt Com Context
  property_count: 13
  slug: flogpt-com-context
layout: provider
modified: '2026-11-08'
name: FloGPT
nav: Providers
network: true
overview: 'FloGPT is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Chatbots, Voice Agents, CRM, and Omnichannel.


  The FloGPT catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FloGPT''s developer surface includes support, engineering blog, getting-started guide, documentation, pricing, and 16 more developer resources.'
plans:
- name: FloGPT Plans Pricing
  plan_count: 5
  slug: flogpt-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: FloGPT API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: flogpt-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 17.9
      score: 12.2
      weight: 0.15
    base: 36.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 29.2
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flogpt-com/flogpt-com-2026-12-08T205959.png
security:
- kind: domain-security
  name: FloGPT Domain Security
  slug: flogpt-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flogpt-com
tags:
- Artificial Intelligence
- Chatbots
- Voice Agents
- CRM
- Omnichannel
website: https://flogpt.com/
---
