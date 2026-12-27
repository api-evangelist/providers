---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: platform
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
    operation_distinctiveness: distinct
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://services.azuga.com
  baseurl_source: declared
  description: The Azuga Ws Oauth API from Azuga — 4 operation(s) for azuga ws oauth.
  name: Azuga Azuga Ws Oauth API
  phrasing_intents:
  - id: put_azuga_ws_oauth_v3_assets_35abce75_0f47_11ed_8365_0b43f444e82c_json
    intent: Update a vehicle asset
    question: How do I update an asset's details over OAuth?
  - id: post_azuga_ws_oauth_v3_assets_create
    intent: Create a vehicle asset
    question: How do I add a new vehicle asset over OAuth?
  - id: post_azuga_ws_oauth_v3_geomarks_create_json
    intent: Create a geofence
    question: How do I create a geofence over OAuth?
  - id: get_azuga_ws_oauth_v3_v3id
    intent: Get an OAuth config
    question: How do I fetch an OAuth configuration by v3 id?
  - id: post_azuga_ws_oauth_v3_v3id
    intent: List assets for an OAuth config
    question: How do I list vehicle assets for an OAuth config?
  phrasing_ops: 5
  slug: azuga-azuga-ws-oauth-api
artifact_total: 11
asyncapis:
- description: ''
  name: Azuga Webhooks
  slug: azuga-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/azuga/plans/azuga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azuga-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/azuga/rules/azuga-rules.yml
  title: ''
  type: Spectral
  url: rules/azuga-rules.yml
- group: design
  href: https://artifacts.apis.io/azuga/json-ld/azuga-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azuga-context.jsonld
- group: design
  href: https://artifacts.apis.io/azuga/vocabulary/azuga-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azuga-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azuga/asyncapi/azuga-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/azuga-webhooks.yml
- group: design
  href: https://artifacts.apis.io/azuga/data-model/azuga-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azuga-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.azuga.com/security
- group: auth
  href: https://artifacts.apis.io/azuga/authentication/azuga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azuga-authentication.yml
- group: design
  href: https://artifacts.apis.io/azuga/conformance/azuga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azuga-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azuga/llms/azuga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azuga-llms.txt
- group: other
  href: https://artifacts.apis.io/azuga/hosts/azuga-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azuga-hosts.yml
- group: other
  href: https://artifacts.apis.io/azuga/vendors/azuga-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azuga-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.azuga.com/help-center
- group: auth
  title: ''
  type: Security
  url: https://www.azuga.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azuga.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.azuga.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.azuga.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.azuga.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.azuga.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.azuga.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.azuga.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.azuga.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.azugaeld.com/
- group: auth
  href: https://artifacts.apis.io/azuga/security/azuga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azuga-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/azuga/security/azuga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azuga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.azuga.com
- group: other
  href: https://artifacts.apis.io/azuga/privacy/azuga-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azuga-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azuga/compliance/azuga-compliance.yml
  title: ''
  type: Attestations
  url: compliance/azuga-compliance.yml
coverage:
  checked: '2026-10-14'
  detail: The developer portal provides reference documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is publicly accessible.
  evidence:
  - status: 200
    url: https://developer.azuga.com/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Azuga provides comprehensive fleet management software and GPS tracking solutions, delivering an end‑to‑end platform that includes AI‑powered dashcams, insurance tools, telematics, driver safety analytics, and customizable reporting. The service helps businesses of all sizes maximize vehicle ROI, reduce operational costs, ensure regulatory compliance, and improve driver behavior through real‑time insights and automated alerts.
finops:
- has_sources: true
  method: derived
  name: Azuga Finops
  primary_unit: subscription
  service_category: ''
  slug: azuga-finops
  template: false
image: https://cdn.prod.website-files.com/5bc4b66f898dce69ebbe7ca9/68112a7cb6955eddec782950_Opengraph%20Thumbnail%20New%20UI.webp
json_schemas:
- name: PostAzugaWsOauthV3AssetsCreateResponse
  property_count: 2
  slug: azuga-post-azuga-ws-oauth-v3-assets-create-response
jsonld:
- class_count: 1
  name: Azuga Context
  property_count: 2
  slug: azuga-context
layout: provider
modified: '2026-10-13'
name: Azuga
nav: Providers
network: true
overview: 'Azuga is listed with 1 API on the [APIs.io](https://apis.io/) network: Azuga Ws Oauth API. Tagged areas include Company, Fleet Management, GPS Tracking, Telematics, and Software-as-a-Service.


  The Azuga catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Azuga''s developer surface includes authentication, support, pricing, changelog, engineering blog, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: Azuga Plans Pricing
  plan_count: 4
  slug: azuga-plans-pricing
- name: Azuga Price Estimates
  plan_count: 0
  slug: azuga-price-estimates
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Azuga API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: azuga-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 43.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/azuga/azuga-2026-11-03T121457.png
security:
- kind: authentication
  name: Azuga Authentication
  slug: azuga-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Azuga Domain Security
  slug: azuga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Azuga Trust Center
  slug: azuga-trust-center
  summary_line: SOC 2, ISO 27001
slug: azuga
tags:
- Company
- Fleet Management
- GPS Tracking
- Telematics
- Software-as-a-Service
website: https://www.azuga.com
---
