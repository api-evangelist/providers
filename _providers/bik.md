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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BIK REST API documented at the developer portal.
  name: BIK API
  slug: bik-api-2
- description: BIK API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: BIK API
  slug: bik-api
artifact_total: 16
asyncapis:
- description: ''
  name: Bik Webhooks
  slug: bik-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/bik/rate-limits/bik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bik/plans/bik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bik-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bik/rules/bik-rules.yml
  title: ''
  type: Spectral
  url: rules/bik-rules.yml
- group: design
  href: https://artifacts.apis.io/bik/json-ld/bik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bik-context.jsonld
- group: design
  href: https://artifacts.apis.io/bik/vocabulary/bik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bik-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bik/asyncapi/bik-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bik-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bik/data-model/bik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bik-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bik/authentication/bik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bik-authentication.yml
- group: design
  href: https://artifacts.apis.io/bik/conformance/bik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bik-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bik/llms/bik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bik-llms.txt
- group: auth
  href: https://artifacts.apis.io/bik/well-known/bik-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bik-help-security.txt
- group: agent
  href: https://artifacts.apis.io/bik/well-known/bik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bik-well-known.yml
- group: other
  href: https://artifacts.apis.io/bik/hosts/bik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bik-hosts.yml
- group: other
  href: https://artifacts.apis.io/bik/vendors/bik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bik-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.bik.ai/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.bik.ai/en/articles/8912240-prerequisites-for-onboarding-on-bik
- group: auth
  href: https://artifacts.apis.io/bik/security/bik-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bik/security/bik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bik.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bik.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://bik.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bik.ai/bik-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bik.ai/bik-privacy-policy
- group: company
  title: ''
  type: About
  url: https://bik.ai/about-us
created: '2026-12-10'
description: BIK is an AI-driven commerce platform offering a suite of agentic AI tools for acquisition, retention, and support. Their solution provides over 100 ready-to-use AI commerce agents that integrate with eCommerce workflows, helping brands boost conversions, improve customer service, and increase lifetime value. BIK positions itself as a next‑generation CRM for eCommerce, targeting both direct‑to‑consumer brands and larger enterprises, and emphasizes a no‑code approach to building custom AI agents.
image: https://cdn.bikayi.app/ci/images/OG.png
json_schemas:
- name: PostIntegrationsBikplatformfunctionsBikcheckoutRequest
  property_count: 2
  slug: bik-post-integrations-bikplatformfunctions-bikcheckout-request
- name: PostIntegrationsBikplatformfunctionsCustomersCreateorupdateR
  property_count: 12
  slug: bik-post-integrations-bikplatformfunctions-customers-createorupdate-r
- name: PostIntegrationsBikplatformfunctionsCustomersGetResponse
  property_count: 1
  slug: bik-post-integrations-bikplatformfunctions-customers-get-response
- name: PostIntegrationsBikplatformfunctionsProductsCreateorupdateRe
  property_count: 1
  slug: bik-post-integrations-bikplatformfunctions-products-createorupdate-re
- name: PostIntegrationsBikplatformfunctionsProductsCreateorupdateRe2
  property_count: 10
  slug: bik-post-integrations-bikplatformfunctions-products-createorupdate-re2
- name: PostIntegrationsBikplatformfunctionsProductsGetResponse
  property_count: 11
  slug: bik-post-integrations-bikplatformfunctions-products-get-response
jsonld:
- class_count: 52
  name: Bik Context
  property_count: 65
  slug: bik-context
layout: provider
modified: '2026-12-10'
name: BIK
nav: Providers
network: true
overview: 'BIK is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, CRM, AI Agents, and E-Commerce.


  The BIK catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BIK''s developer surface includes authentication, support, getting-started guide, documentation, pricing, and 19 more developer resources.'
plans:
- name: BIK Plans Pricing
  plan_count: 3
  slug: bik-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: BIK Rate Limits
  slug: bik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: BIK API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: bik-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 42.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 44.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BIK Authentication
  slug: bik-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BIK Domain Security
  slug: bik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BIK Trust Center
  slug: bik-trust-center
  summary_line: trust center published
slug: bik
tags:
- Artificial Intelligence
- Commerce
- CRM
- AI Agents
- E-Commerce
website: https://bik.ai/
---
