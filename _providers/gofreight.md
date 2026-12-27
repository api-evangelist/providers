---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: GoFreight API (no public contract discovered)
  name: GoFreight API
  slug: gofreight-api
- baseURL: https://api.core.gofreight.co
  baseurl_source: declared
  description: GoFreight api API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoFreight api API
  slug: api-api
- baseURL: https://api.core.gofreight.co
  baseurl_source: declared
  description: GoFreight core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoFreight core API
  slug: core-api
- baseURL: https://api.core.gofreight.co
  baseurl_source: declared
  description: GoFreight webhooks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GoFreight webhooks API
  slug: webhooks-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/gofreight/capabilities/gofreight-capability-edges.yml
  title: GoFreight Business Capability Map
  type: CapabilityMap
  url: capabilities/gofreight-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gofreight.com/
- group: design
  href: https://artifacts.apis.io/gofreight/rules/gofreight-rules.yml
  title: ''
  type: Spectral
  url: rules/gofreight-rules.yml
- group: design
  href: https://artifacts.apis.io/gofreight/json-ld/gofreight-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gofreight-context.jsonld
- group: design
  href: https://artifacts.apis.io/gofreight/vocabulary/gofreight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gofreight-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gofreight/data-model/gofreight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gofreight-data-model.yml
- group: design
  href: https://artifacts.apis.io/gofreight/conformance/gofreight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gofreight-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gofreight/llms/gofreight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gofreight-llms.txt
- group: other
  href: https://artifacts.apis.io/gofreight/hosts/gofreight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gofreight-hosts.yml
- group: other
  href: https://artifacts.apis.io/gofreight/vendors/gofreight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gofreight-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gofreight/security/gofreight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gofreight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gofreight.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://gofreight.com/get-demo
- group: operate
  title: ''
  type: Support
  url: https://gofreight.com/security
- group: company
  title: ''
  type: Blog
  url: https://gofreight.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gofreight.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gofreight.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gofreight.com/privacy-policy
coverage:
  checked: '2026-12-02'
  detail: Developer portal pages render via JavaScript and cannot be read without a headless browser.
  evidence:
  - status: 200
    url: https://developers.gofreight.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GoFreight provides an AI‑powered freight forwarding software platform that simplifies logistics for forwarders. The all‑in‑one TMS offers modules for customs management, rate quoting, shipment tracking, customer portals, workflow automation, billing, analytics and integrations. It aims to help freight forwarders improve service, reduce errors, scale operations without hiring more staff, and win more business.
image: https://gofreight.com/hubfs/New%20Website/theme%20assets/feature-img.jpg
json_schemas:
- name: DeleteApiV1WebhookRefResponse
  property_count: 1
  slug: gofreight-delete-api-v1-webhook-ref-response
- name: GetApiV1AsyncTasksStatusRefReplaceResponse
  property_count: 3
  slug: gofreight-get-api-v1-async-tasks-status-ref-replace-response
- name: GetApiV1ContainerResponse
  property_count: 13
  slug: gofreight-get-api-v1-container-response
- name: GetApiV1InvoicesCustomFieldResponse
  property_count: 1
  slug: gofreight-get-api-v1-invoices-custom-field-response
- name: GetApiV1ShipmentsMasterBillsOnceResponse
  property_count: 2
  slug: gofreight-get-api-v1-shipments-master-bills-once-response
- name: GetApiV1WebhookRefResponse
  property_count: 1
  slug: gofreight-get-api-v1-webhook-ref-response
- name: GetApiV1WebhookResponse
  property_count: 1
  slug: gofreight-get-api-v1-webhook-response
- name: PatchApiV1InvoicesRequest
  property_count: 4
  slug: gofreight-patch-api-v1-invoices-request
- name: PatchApiV1InvoicesResponse
  property_count: 3
  slug: gofreight-patch-api-v1-invoices-response
- name: PostApiV1InvoicesRefPrintResponse
  property_count: 2
  slug: gofreight-post-api-v1-invoices-ref-print-response
- name: PostApiV1ShipmentsOceanImportMblRequest
  property_count: 1
  slug: gofreight-post-api-v1-shipments-ocean-import-mbl-request
- name: PostApiV1ShipmentsOceanImportMblResponse
  property_count: 1
  slug: gofreight-post-api-v1-shipments-ocean-import-mbl-response
- name: PostApiV1WebhookRequest
  property_count: 3
  slug: gofreight-post-api-v1-webhook-request
- name: PostApiV1WebhookResponse
  property_count: 1
  slug: gofreight-post-api-v1-webhook-response
jsonld:
- class_count: 17
  name: Gofreight Context
  property_count: 23
  slug: gofreight-context
layout: provider
modified: '2026-12-02'
name: GoFreight
nav: Providers
network: true
overview: 'GoFreight is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including api API, core API, webhooks API, and 1 more. Tagged areas include Company, Freight, Logistics, Software, and TMS.


  The GoFreight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoFreight''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 13 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: GoFreight API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: gofreight-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 27.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 26.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: unknown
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
screenshot: https://apis.io/screenshots/gofreight/gofreight-2026-12-08T212733.png
security:
- kind: domain-security
  name: GoFreight Domain Security
  slug: gofreight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gofreight
tags:
- Company
- Freight
- Logistics
- Software
- TMS
website: https://gofreight.com/
---
