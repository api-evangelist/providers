---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: WriteStack provides tools for Substack creators to schedule, analyze, and monetize newsletters via a developer portal.
  name: WriteStack API
  slug: writestack-api-2
- description: The Access Groups API from WriteStack, for access groups.
  name: WriteStack Access Groups API
  slug: writestack-access-groups-api
- description: The API Keys API from WriteStack, for api keys.
  name: WriteStack API Keys API
  slug: writestack-api-keys-api
- description: The Billing API from WriteStack, for billing.
  name: WriteStack Billing API
  slug: writestack-billing-api
- description: The Deployments API from WriteStack, for deployments.
  name: WriteStack Deployments API
  slug: writestack-deployments-api
- description: The Domains API from WriteStack, for domains.
  name: WriteStack Domains API
  slug: writestack-domains-api
- description: The Observability API from WriteStack, for observability.
  name: WriteStack Observability API
  slug: writestack-observability-api
- description: The Projects API from WriteStack, for projects.
  name: WriteStack Projects API
  slug: writestack-projects-api
- description: The Registrar API from WriteStack, for registrar.
  name: WriteStack Registrar API
  slug: writestack-registrar-api
- description: The Speed Insights API from WriteStack, for speed insights.
  name: WriteStack Speed Insights API
  slug: writestack-speed-insights-api
- description: The User API from WriteStack, for user.
  name: WriteStack User API
  slug: writestack-user-api
- description: The Web API from WriteStack, for web.
  name: WriteStack Web API
  slug: writestack-web-api
- description: The Webhooks API from WriteStack, for webhooks.
  name: WriteStack Webhooks API
  slug: writestack-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Writestack Webhooks
  slug: writestack-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/writestack/mcp/writestack-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/writestack-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/writestack/well-known/writestack-vercel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/writestack-vercel-security.txt
- group: start
  title: ''
  type: Login
  url: https://www.writestack.io/login
- group: commercial
  href: https://artifacts.apis.io/writestack/plans/writestack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/writestack-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/writestack/rules/writestack-rules.yml
  title: ''
  type: Spectral
  url: rules/writestack-rules.yml
- group: design
  href: https://artifacts.apis.io/writestack/json-ld/writestack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/writestack-context.jsonld
- group: design
  href: https://artifacts.apis.io/writestack/vocabulary/writestack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/writestack-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/writestack/asyncapi/writestack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/writestack-webhooks.yml
- group: design
  href: https://artifacts.apis.io/writestack/data-model/writestack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/writestack-data-model.yml
- group: auth
  href: https://artifacts.apis.io/writestack/authentication/writestack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/writestack-authentication.yml
- group: design
  href: https://artifacts.apis.io/writestack/conformance/writestack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/writestack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/writestack/llms/writestack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/writestack-llms.txt
- group: agent
  href: https://artifacts.apis.io/writestack/well-known/writestack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/writestack-well-known.yml
- group: other
  href: https://artifacts.apis.io/writestack/hosts/writestack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/writestack-hosts.yml
- group: other
  href: https://artifacts.apis.io/writestack/vendors/writestack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/writestack-vendors.yml
- group: auth
  href: https://artifacts.apis.io/writestack/security/writestack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writestack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.writestack.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.writestack.io/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://www.writestack.io/#pricing
- group: company
  title: ''
  type: Blog
  url: https://www.writestack.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.writestack.io/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.writestack.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.writestack.io/privacy
- group: commercial
  href: https://artifacts.apis.io/writestack/terms/writestack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/writestack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/writestack/privacy/writestack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/writestack-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/writestack/data-license/writestack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/writestack-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.writestack.io/tools
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: WriteStack is a Substack growth platform that helps creators schedule, analyze, and monetize their Substack newsletters. It offers tools to draft notes, schedule posts, track audience engagement, and provides a writing coach to generate outlines. The service aims to streamline content creation, improve subscriber growth, and give creators analytics to optimize their newsletters.
json_schemas:
- name: PostV1BillingBuyRequest
  property_count: 2
  slug: writestack-post-v1-billing-buy-request
- name: PostV1BillingBuyResponse
  property_count: 3
  slug: writestack-post-v1-billing-buy-response
- name: PostV1RegistrarDomainsPriceRequest
  property_count: 1
  slug: writestack-post-v1-registrar-domains-price-request
- name: PostV1RegistrarDomainsSearchRequest
  property_count: 1
  slug: writestack-post-v1-registrar-domains-search-request
jsonld:
- class_count: 4
  name: Writestack Context
  property_count: 6
  slug: writestack-context
layout: provider
modified: '2026-10-27'
name: WriteStack
nav: Providers
network: true
overview: 'WriteStack is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Access Groups API, API Keys API, Billing API, and 10 more. Tagged areas include Company, Substack, Growth, Analytics, and Content Creation.


  The WriteStack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WriteStack''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: WriteStack Plans Pricing
  plan_count: 3
  slug: writestack-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: WriteStack API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: writestack-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 29.5
    developer_ergonomics: 29.1
    discoverability: 78.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/writestack/writestack-2026-11-03T150248.png
security:
- kind: authentication
  name: WriteStack Authentication
  slug: writestack-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WriteStack Domain Security
  slug: writestack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: writestack
tags:
- Company
- Substack
- Growth
- Analytics
- Content Creation
website: https://www.writestack.io/
---
