---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: false
    event_surface_described: false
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.larvabot.com
  baseurl_source: declared
  description: 'Larvabot API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Larvabot API
  slug: larvabot-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/larvabot-com/plans/larvabot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/larvabot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/larvabot-com/rules/larvabot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/larvabot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/larvabot-com/json-ld/larvabot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/larvabot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/larvabot-com/vocabulary/larvabot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/larvabot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/larvabot-com/data-model/larvabot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/larvabot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/larvabot-com/conformance/larvabot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/larvabot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/larvabot-com/llms/larvabot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/larvabot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/larvabot-com/well-known/larvabot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/larvabot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/larvabot-com/hosts/larvabot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/larvabot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/larvabot-com/vendors/larvabot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/larvabot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://larvabot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://larvabot.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.larvabot.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://larvabot.com/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://larvabot.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/larvabot-com/security/larvabot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/larvabot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://larvabot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://larvabot.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://larvabot.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://larvabot.com/blog
- group: operate
  title: ''
  type: Support
  url: https://larvabot.com/contact
coverage:
  checked: '2026-11-14'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI, GraphQL, AsyncAPI, or WSDL files were found.
  evidence:
  - status: 200
    url: https://larvabot.com/docs/reference/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Larvabot provides a platform for agencies and freelancers to find and acquire clients through AI‑powered outreach. It aggregates public leads from websites, forums, and social networks, then helps users draft personalized emails, messages, and reports. The service includes free quota guards, integration with Claude, Zapier, Make, and other tools, and offers a flat‑fee pricing model with unlimited use. Documentation, pricing, and integration guides are publicly available.
image: https://larvabot.com/landing/opengraph-image-s9xnq?ccebb83e6c9b18dc
json_schemas:
- name: GetConversationsResponse
  property_count: 16
  slug: larvabot-com-get-conversations-response
- name: GetLeadsResponse
  property_count: 21
  slug: larvabot-com-get-leads-response
- name: GetMeResponse
  property_count: 3
  slug: larvabot-com-get-me-response
- name: GetProjectsResponse
  property_count: 3
  slug: larvabot-com-get-projects-response
jsonld:
- class_count: 4
  name: Larvabot Com Context
  property_count: 32
  slug: larvabot-com-context
layout: provider
modified: '2026-11-14'
name: Larvabot
nav: Providers
network: true
overview: 'Larvabot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agency, Lead Generation, Artificial Intelligence, Marketing, and Software-as-a-Service.


  The Larvabot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Larvabot''s developer surface includes API reference, getting-started guide, documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Larvabot Plans Pricing
  plan_count: 4
  slug: larvabot-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Larvabot API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: larvabot-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/larvabot-com/larvabot-com-2026-12-08T223942.png
security:
- kind: domain-security
  name: Larvabot Domain Security
  slug: larvabot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: larvabot-com
tags:
- Agency
- Lead Generation
- Artificial Intelligence
- Marketing
- Software-as-a-Service
website: https://larvabot.com/
---
