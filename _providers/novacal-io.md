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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Novacal scheduling platform, documented at the developer portal.
  name: Novacal API
  slug: novacal-api
- baseURL: https://api.novacal.io
  baseurl_source: declared
  description: 'Novacal API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Novacal API
  slug: novacal-io-api
artifact_total: 13
asyncapis:
- description: ''
  name: Novacal Io Webhooks
  slug: novacal-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/novacal-io/plans/novacal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novacal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/novacal-io/rules/novacal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/novacal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/novacal-io/json-ld/novacal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novacal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/novacal-io/vocabulary/novacal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novacal-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/novacal-io/asyncapi/novacal-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/novacal-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/novacal-io/data-model/novacal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novacal-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/novacal-io/conformance/novacal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novacal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novacal-io/llms/novacal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novacal-io-llms.txt
- group: other
  href: https://artifacts.apis.io/novacal-io/a2a/novacal-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/novacal-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/novacal-io/hosts/novacal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novacal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/novacal-io/vendors/novacal-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novacal-io-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://novacal.io/solutions/libraries
- group: start
  title: ''
  type: DeveloperPortal
  url: https://novacal.io/solutions/developers
- group: auth
  href: https://artifacts.apis.io/novacal-io/security/novacal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novacal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novacal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.novacal.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.novacal.io/
- group: operate
  title: ''
  type: Support
  url: https://help.novacal.io/
- group: company
  title: ''
  type: Blog
  url: https://novacal.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://novacal.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novacal.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novacal.io/privacy-policy
coverage:
  checked: '2026-11-19'
  detail: Documentation pages return JavaScript shells and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.novacal.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Novacal provides a modern scheduling software platform that enables teams and businesses to book appointments, manage group meetings, and automate workflows. It offers features such as calendar sync, routing forms, collective events, and AI‑assisted scheduling, supporting integrations with Google, Outlook, iCloud, and Zoho. The service targets professionals across industries, offering white‑labeling, custom domains, and a developer API for programmatic access.
image: https://novacal.io/images/cover.png
json_schemas:
- name: GetV1EventsIdCancelResponse
  property_count: 2
  slug: novacal-io-get-v1-events-id-cancel-response
- name: GetV1WebhooksIdTestResponse
  property_count: 2
  slug: novacal-io-get-v1-webhooks-id-test-response
- name: PostV1ContactsResponse
  property_count: 2
  slug: novacal-io-post-v1-contacts-response
- name: PostV1EventsResponse
  property_count: 2
  slug: novacal-io-post-v1-events-response
- name: PutV1EventsIdCancelResponse
  property_count: 2
  slug: novacal-io-put-v1-events-id-cancel-response
- name: PutV1EventsIdResponse
  property_count: 2
  slug: novacal-io-put-v1-events-id-response
jsonld:
- class_count: 18
  name: Novacal Io Context
  property_count: 5
  slug: novacal-io-context
layout: provider
modified: '2026-11-19'
name: Novacal
nav: Providers
network: true
overview: 'Novacal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Software-as-a-Service, Calendar, and Automation.


  The Novacal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Novacal''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Novacal Plans Pricing
  plan_count: 4
  slug: novacal-io-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Novacal API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: novacal-io-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.47
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novacal Domain Security
  slug: novacal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novacal-io
tags:
- Scheduling
- Software-as-a-Service
- Calendar
- Automation
website: https://novacal.io/
---
