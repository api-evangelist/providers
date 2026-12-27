---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: TradeAware API provides access to satellite imagery analytics, plot uploads, risk assessments, and related data for supply chain monitoring.
  name: TradeAware API
  slug: tradeaware-api
- baseURL: https://api.tradeaware.live-eo.com
  baseurl_source: declared
  description: LiveEO API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: LiveEO API
  slug: liveeo-api
artifact_total: 15
asyncapis:
- description: ''
  name: Liveeo Webhooks
  slug: liveeo-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/liveeo/plans/liveeo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveeo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liveeo/rules/liveeo-rules.yml
  title: ''
  type: Spectral
  url: rules/liveeo-rules.yml
- group: design
  href: https://artifacts.apis.io/liveeo/json-ld/liveeo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liveeo-context.jsonld
- group: design
  href: https://artifacts.apis.io/liveeo/vocabulary/liveeo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liveeo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/liveeo/asyncapi/liveeo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/liveeo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/liveeo/data-model/liveeo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liveeo-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.live-eo.com/security
- group: auth
  href: https://artifacts.apis.io/liveeo/authentication/liveeo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liveeo-authentication.yml
- group: design
  href: https://artifacts.apis.io/liveeo/conformance/liveeo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liveeo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liveeo/llms/liveeo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveeo-llms.txt
- group: auth
  href: https://artifacts.apis.io/liveeo/well-known/liveeo-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liveeo-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/liveeo/well-known/liveeo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liveeo-well-known.yml
- group: other
  href: https://artifacts.apis.io/liveeo/hosts/liveeo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liveeo-hosts.yml
- group: other
  href: https://artifacts.apis.io/liveeo/vendors/liveeo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liveeo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.live-eo.com/tradeaware/additional-resources/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.live-eo.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.live-eo.com/sign-up-tradeware
- group: auth
  title: ''
  type: Security
  url: https://www.live-eo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.live-eo.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.live-eo.com/company/press
- group: company
  title: ''
  type: Blog
  url: https://www.live-eo.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.live-eo.com/tradeaware/using-the-tradeaware-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.live-eo.com/tradeaware/readme/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.live-eo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/live-eo
- group: auth
  href: https://artifacts.apis.io/liveeo/security/liveeo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liveeo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/liveeo/security/liveeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.live-eo.com
coverage:
  checked: '2026-12-06'
  detail: Documentation is served as a JavaScript-rendered GitBook site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.live-eo.com/tradeaware/using-the-tradeaware-api/api-reference
  - status: 200
    url: https://docs.live-eo.com/tradeaware/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: LiveEO provides AI‑powered satellite‑imagery analytics for enterprises to monitor and mitigate infrastructure, supply‑chain and environmental risks. Their platform transforms raw satellite data into actionable insights across vegetation encroachment, pipeline interference, deforestation and regulatory compliance, serving utilities, oil & gas operators, commodity traders and other complex‑risk organisations.
image: https://cdn.prod.website-files.com/6899a337ae7b243e6e1fdb5f/689d6a27f4a69869f91b8eb4_opengraph-liveeo.png
json_schemas:
- name: GetAttachmentsIdResponse
  property_count: 7
  slug: liveeo-get-attachments-id-response
- name: GetDdsFetchDdsDataResponse
  property_count: 5
  slug: liveeo-get-dds-fetch-dds-data-response
- name: GetWebhooksIdAttemptsResponse
  property_count: 8
  slug: liveeo-get-webhooks-id-attempts-response
- name: GetWebhooksIdResponse
  property_count: 7
  slug: liveeo-get-webhooks-id-response
- name: GetWebhooksResponse
  property_count: 7
  slug: liveeo-get-webhooks-response
- name: PostProductsResponse
  property_count: 13
  slug: liveeo-post-products-response
jsonld:
- class_count: 22
  name: Liveeo Context
  property_count: 35
  slug: liveeo-context
layout: provider
modified: '2026-12-06'
name: LiveEO
nav: Providers
network: true
overview: 'LiveEO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, Artificial Intelligence, Risk Management, and Environmental.


  The LiveEO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LiveEO''s developer surface includes authentication, signup flow, engineering blog, API reference, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: LiveEO Plans Pricing
  plan_count: 1
  slug: liveeo-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: LiveEO API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: liveeo-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 44.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
screenshot: https://apis.io/screenshots/liveeo/liveeo-2026-12-08T224959.png
security:
- kind: authentication
  name: LiveEO Authentication
  slug: liveeo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LiveEO Domain Security
  slug: liveeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LiveEO Trust Center
  slug: liveeo-trust-center
  summary_line: SOC 2, ISO 27001
slug: liveeo
tags:
- Company
- Satellite
- Artificial Intelligence
- Risk Management
- Environmental
- Infrastructure
website: https://www.live-eo.com
---
