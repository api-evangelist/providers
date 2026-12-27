---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.minut.com
  baseurl_source: declared
  description: Minut API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Minut API
  slug: minut-api
artifact_total: 13
asyncapis:
- description: ''
  name: Minut Webhooks
  slug: minut-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/minut/plans/minut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minut-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minut/rules/minut-rules.yml
  title: ''
  type: Spectral
  url: rules/minut-rules.yml
- group: design
  href: https://artifacts.apis.io/minut/json-ld/minut-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minut-context.jsonld
- group: design
  href: https://artifacts.apis.io/minut/vocabulary/minut-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minut-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minut/asyncapi/minut-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/minut-webhooks.yml
- group: design
  href: https://artifacts.apis.io/minut/data-model/minut-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minut-data-model.yml
- group: auth
  href: https://artifacts.apis.io/minut/authentication/minut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minut-authentication.yml
- group: design
  href: https://artifacts.apis.io/minut/conformance/minut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minut-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minut/llms/minut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minut-llms.txt
- group: auth
  href: https://artifacts.apis.io/minut/well-known/minut-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/minut-support-security.txt
- group: agent
  href: https://artifacts.apis.io/minut/well-known/minut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minut-well-known.yml
- group: other
  href: https://artifacts.apis.io/minut/hosts/minut-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minut-hosts.yml
- group: other
  href: https://artifacts.apis.io/minut/vendors/minut-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minut-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minut.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.minut.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.minut.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minut.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.minut.com/pricing
- group: start
  title: ''
  type: Login
  url: https://api.minut.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://www.minut.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.minut.com/
- group: auth
  href: https://artifacts.apis.io/minut/security/minut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.minut.com
coverage:
  checked: '2026-12-16'
  detail: Developer documentation at https://api.minut.com/latest/docs is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.minut.com/latest/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Minut provides a proactive property insights platform that automates guest messaging, monitors environmental conditions with sensors, and offers AI‑driven analytics for short‑stay hosts, hotels, and multifamily properties. Their solutions include noise, smoke, crowd, and water‑leak detection, as well as a Model Context Protocol (MCP) server for AI assistants to securely access property data.
image: https://assets.minut.com/images/meta-img.jpg
json_schemas:
- name: GetOrganizationsOrganizationidWebhooksHookidResponse
  property_count: 8
  slug: minut-get-organizations-organizationid-webhooks-hookid-response
- name: PatchOrganizationsOrganizationidWebhooksHookidResponse
  property_count: 8
  slug: minut-patch-organizations-organizationid-webhooks-hookid-response
- name: PostOrganizationsOrganizationidWebhooksRequest
  property_count: 3
  slug: minut-post-organizations-organizationid-webhooks-request
- name: PostOrganizationsOrganizationidWebhooksResponse
  property_count: 9
  slug: minut-post-organizations-organizationid-webhooks-response
- name: PostV8OrganizationsOrganizationidWebhooksResponse
  property_count: 9
  slug: minut-post-v8-organizations-organizationid-webhooks-response
- name: PostWebhooksRequest
  property_count: 3
  slug: minut-post-webhooks-request
jsonld:
- class_count: 28
  name: Minut Context
  property_count: 24
  slug: minut-context
layout: provider
modified: '2026-12-16'
name: Minut
nav: Providers
network: true
overview: 'Minut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Smart Sensors, Residential Buildings, and Guest Messaging.


  The Minut catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Minut''s developer surface includes authentication, support, pricing, engineering blog, documentation, and 18 more developer resources.'
plans:
- name: Minut Plans Pricing
  plan_count: 5
  slug: minut-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Minut API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: minut-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    base: 41.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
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
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Minut Authentication
  slug: minut-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Minut Domain Security
  slug: minut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minut
tags:
- Property Management
- Smart Sensors
- Residential Buildings
- Guest Messaging
website: https://www.minut.com
---
