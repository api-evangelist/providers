---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for reading CallSync workspace data such as calls, CRM tasks and webhook subscriptions, authenticated with a workspace API key sent as an Authorization Bearer header.
  name: CallSync API
  slug: callsync-api
- baseURL: https://mcp.callsyncapp.com
  baseurl_source: declared
  description: 'CallSync API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: CallSync API
  slug: callsyncapp-com-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/callsyncapp-com/capabilities/callsyncapp-com-capability-edges.yml
  title: CallSync Business Capability Map
  type: CapabilityMap
  url: capabilities/callsyncapp-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/callsyncapp-com/plans/callsyncapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callsyncapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/rules/callsyncapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/callsyncapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/json-ld/callsyncapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callsyncapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/vocabulary/callsyncapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callsyncapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/data-model/callsyncapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callsyncapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/conventions/callsyncapp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callsyncapp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callsyncapp-com/authentication/callsyncapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callsyncapp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/lifecycle/callsyncapp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callsyncapp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/errors/callsyncapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callsyncapp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callsyncapp-com/conformance/callsyncapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callsyncapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/callsyncapp-com/well-known/callsyncapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callsyncapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/callsyncapp-com/hosts/callsyncapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callsyncapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/callsyncapp-com/vendors/callsyncapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callsyncapp-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://callsyncapp.com/media/callsync-intro-en.mp4?v=da5c9f9a27
- group: auth
  href: https://artifacts.apis.io/callsyncapp-com/security/callsyncapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callsyncapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callsyncapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.callsyncapp.com/
- group: operate
  title: ''
  type: Support
  url: https://help.callsyncapp.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.callsyncapp.com/how-it-works/
- group: design
  title: ''
  type: Webhooks
  url: https://help.callsyncapp.com/webhook-guide/
- group: agent
  title: ''
  type: MCPServer
  url: https://help.callsyncapp.com/connect-ai-agent/
- group: company
  title: ''
  type: Blog
  url: https://callsyncapp.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://callsyncapp.com/pricing/
- group: company
  title: ''
  type: About
  url: https://callsyncapp.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://callsyncapp.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://dash.callsyncapp.com/signup
- group: start
  title: ''
  type: Login
  url: https://dash.callsyncapp.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callsyncapp.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callsyncapp.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/callsyncapp-com/terms/callsyncapp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callsyncapp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callsyncapp-com/privacy/callsyncapp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callsyncapp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callsyncapp-com/eligibility/callsyncapp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callsyncapp-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/callsyncapp-com/data-license/callsyncapp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callsyncapp-com-data-license.yml
created: '2026-11-03'
description: CallSync is a bootstrapped business call tracking software company based in Panipat, India, founded by Yogesh Bhardwaj and Ramdiya in March 2026. An Android app on staff phones syncs SIM call logs, missed callbacks and call recordings into one team dashboard without changing numbers, alongside contacts, notes, a sales CRM and AI transcripts. CallSync publishes a REST API (base URL https://mcp.callsyncapp.com/api/v1, Bearer API key), webhooks, and a remote MCP connector for ChatGPT and Claude.
finops:
- has_sources: true
  method: derived
  name: CallSync Finops
  primary_unit: seat
  service_category: ''
  slug: callsyncapp-com-finops
  template: false
image: https://callsyncapp.com/media/callsync-intro-cover.jpg?v=0409289474
json_schemas:
- name: PostApiV1CallsRequest
  property_count: 5
  slug: callsyncapp-com-post-api-v1-calls-request
- name: PostApiV1CallsResponse
  property_count: 3
  slug: callsyncapp-com-post-api-v1-calls-response
- name: PostCrmActivitiesRequest
  property_count: 4
  slug: callsyncapp-com-post-crm-activities-request
- name: PostCrmContactsRequest
  property_count: 13
  slug: callsyncapp-com-post-crm-contacts-request
- name: PostCrmTasksRequest
  property_count: 8
  slug: callsyncapp-com-post-crm-tasks-request
- name: PostWebhooksRequest
  property_count: 2
  slug: callsyncapp-com-post-webhooks-request
jsonld:
- class_count: 20
  name: Callsyncapp Com Context
  property_count: 34
  slug: callsyncapp-com-context
layout: provider
mcp_servers:
- description: ''
  name: CallSync MCP Server
  slug: https-help-callsyncapp-com-connect-ai-agent
modified: '2026-11-03'
name: CallSync
nav: Providers
network: true
overview: 'CallSync is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Call Tracking, Call Recording, Android, and Sales CRM.


  The CallSync catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CallSync''s developer surface includes authentication, documentation, support, getting-started guide, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: CallSync Plans Pricing
  plan_count: 5
  slug: callsyncapp-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: CallSync Rate Limits
  slug: callsyncapp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: CallSync API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: callsyncapp-com-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.59
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 39.5
    discoverability: 70.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callsyncapp-com/callsyncapp-com-2026-12-08T195227.png
security:
- kind: authentication
  name: CallSync Authentication
  slug: callsyncapp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CallSync Domain Security
  slug: callsyncapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: callsyncapp-com
tags:
- Company
- Call Tracking
- Call Recording
- Android
- Sales CRM
- Webhook
- MCP
- AI Agents
website: https://callsyncapp.com/
---
