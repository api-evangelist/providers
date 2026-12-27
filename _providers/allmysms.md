---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: false
    idempotency: documented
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.allmysms.com
  baseurl_source: declared
  description: 'All My SMS API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: All My SMS API
  slug: allmysms-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/allmysms/capabilities/allmysms-capability-edges.yml
  title: All My SMS Business Capability Map
  type: CapabilityMap
  url: capabilities/allmysms-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/allmysms/rules/allmysms-rules.yml
  title: ''
  type: Spectral
  url: rules/allmysms-rules.yml
- group: design
  href: https://artifacts.apis.io/allmysms/json-ld/allmysms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allmysms-context.jsonld
- group: design
  href: https://artifacts.apis.io/allmysms/vocabulary/allmysms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allmysms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/allmysms/data-model/allmysms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allmysms-data-model.yml
- group: design
  href: https://artifacts.apis.io/allmysms/conventions/allmysms-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/allmysms-conventions.yml
- group: design
  href: https://artifacts.apis.io/allmysms/conventions/allmysms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allmysms-conventions.yml
- group: auth
  href: https://artifacts.apis.io/allmysms/authentication/allmysms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allmysms-authentication.yml
- group: design
  href: https://artifacts.apis.io/allmysms/conformance/allmysms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allmysms-conformance.yml
- group: other
  href: https://artifacts.apis.io/allmysms/hosts/allmysms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allmysms-hosts.yml
- group: other
  href: https://artifacts.apis.io/allmysms/vendors/allmysms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allmysms-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.allmysms.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allmysms.com/confidentialite/
- group: start
  title: ''
  type: Login
  url: https://app.allmysms.com/auth/login/?r=Lw==
- group: auth
  href: https://artifacts.apis.io/allmysms/security/allmysms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allmysms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allmysms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.allmysms.com/api-sms/
- group: docs
  title: ''
  type: APIReference
  url: https://www.allmysms.com/api-sms/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allmysms.com/tarifs-sms/
- group: company
  title: ''
  type: Blog
  url: https://www.allmysms.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.allmysms.com/contactez-nous/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allmysms.com/mentions/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages list API endpoints but no machine‑readable OpenAPI or similar spec is provided.
  evidence:
  - status: 200
    url: https://doc.allmysms.com/api/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: All My SMS provides a cloud‑based SMS marketing platform that enables businesses to send bulk SMS, voice messages, and manage contact lists. The service offers REST API endpoints for sending SMS, Mail2SMS, FTP‑based SMS, and integrates with tools like Adobe Campaign, Zapier, Google Calendar, and Blendr.io. It targets sectors such as public administrations, insurance, automotive, finance, education, real estate, media, fashion, healthcare, recruitment, e‑commerce, and tourism, offering pricing plans and a free trial.
image: https://www.allmysms.com/wp-content/uploads/2025/04/vactor_up-1.png
json_schemas:
- name: GetCampaignCampaignidResponse
  property_count: 22
  slug: allmysms-get-campaign-campaignid-response
- name: GetCampaignResponse
  property_count: 4
  slug: allmysms-get-campaign-response
- name: GetSubaccountSubaccountResponse
  property_count: 10
  slug: allmysms-get-subaccount-subaccount-response
- name: PostSmsSendBulkResponse
  property_count: 9
  slug: allmysms-post-sms-send-bulk-response
- name: PostSubaccountRequest2
  property_count: 7
  slug: allmysms-post-subaccount-request2
- name: PostVoiceSendBulkResponse
  property_count: 8
  slug: allmysms-post-voice-send-bulk-response
jsonld:
- class_count: 46
  name: Allmysms Context
  property_count: 65
  slug: allmysms-context
layout: provider
modified: '2026-11-16'
name: All My SMS
nav: Providers
network: true
overview: 'All My SMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Marketing, and Communications.


  The All My SMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  All My SMS''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 17 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: All My SMS API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: allmysms-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.4
      score: 17.9
      weight: 0.15
    base: 31.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allmysms/allmysms-2026-12-08T192002.png
security:
- kind: authentication
  name: All My SMS Authentication
  slug: allmysms-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: All My SMS Domain Security
  slug: allmysms-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: allmysms
tags:
- Company
- SMS
- Marketing
- Communications
website: https://www.allmysms.com/
---
