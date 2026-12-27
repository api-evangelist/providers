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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: TimeToCargo Agentic Access
  operation_count: 16
  slug: timetocargo-com-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://tracking.timetocargo.com
  baseurl_source: declared
  description: The companies API from TimeToCargo, for companies.
  name: TimeToCargo Companies API
  slug: timetocargo-com-companies-api
- baseURL: https://tracking.timetocargo.com
  baseurl_source: declared
  description: The shipments API from TimeToCargo, for shipments.
  name: TimeToCargo Shipments API
  slug: timetocargo-com-shipments-api
- baseURL: https://tracking.timetocargo.com
  baseurl_source: declared
  description: The tracking API from TimeToCargo, for tracking.
  name: TimeToCargo Tracking API
  slug: timetocargo-com-tracking-api
- baseURL: https://tracking.timetocargo.com
  baseurl_source: declared
  description: The tracking-batch API from TimeToCargo, for tracking-batch.
  name: TimeToCargo Tracking Batch API
  slug: timetocargo-com-tracking-batch-api
- baseURL: https://tracking.timetocargo.com
  baseurl_source: declared
  description: The webhooks API from TimeToCargo, for webhooks.
  name: TimeToCargo Webhooks API
  slug: timetocargo-com-webhooks-api
- baseURL: https://tracking.timetocargo.com
  baseurl_source: declared
  description: The API Key API from TimeToCargo, for api key.
  name: TimeToCargo API Key API
  slug: timetocargo-com-api-key-api
artifact_total: 20
asyncapis:
- description: ''
  name: Timetocargo Com Webhooks
  slug: timetocargo-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/timetocargo-com/capabilities/timetocargo-com-capability-edges.yml
  title: TimeToCargo Business Capability Map
  type: CapabilityMap
  url: capabilities/timetocargo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/timetocargo-com/agentic-access/timetocargo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timetocargo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/timetocargo-com/rules/timetocargo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/timetocargo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/timetocargo-com/json-ld/timetocargo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timetocargo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/timetocargo-com/vocabulary/timetocargo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timetocargo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/timetocargo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/timetocargo-com/asyncapi/timetocargo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/timetocargo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/timetocargo-com/data-model/timetocargo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timetocargo-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/timetocargo-com/changelog/timetocargo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/timetocargo-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/timetocargo-com/authentication/timetocargo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timetocargo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/timetocargo-com/errors/timetocargo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/timetocargo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/timetocargo-com/conformance/timetocargo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timetocargo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timetocargo-com/llms/timetocargo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timetocargo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/timetocargo-com/hosts/timetocargo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timetocargo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/timetocargo-com/vendors/timetocargo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timetocargo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/timetocargo-com/security/timetocargo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timetocargo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timetocargo.com
- group: docs
  title: ''
  type: Documentation
  url: https://timetocargo.com/docs/tracking
- group: docs
  title: ''
  type: APIReference
  url: https://timetocargo.com/docs/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://timetocargo.com/docs/tracking
- group: operate
  title: ''
  type: Support
  url: https://timetocargo.com/about
- group: company
  title: ''
  type: Blog
  url: https://timetocargo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timetocargo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timetocargo.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://timetocargo.com/pricing
created: '2026-12-09'
description: TimeToCargo provides a container data and freight visibility platform that aggregates real‑time shipment milestones, carrier updates, and container locations into a single API. Users can monitor shipments via a dashboard or integrate the data into internal systems, benefiting from standardized tracking without managing multiple carrier integrations. The service offers free trials, tiered pricing, and extensive documentation for developers.
image: https://timetocargo.com/opengraph-image.png
json_schemas:
- name: CreateWebhookDto
  property_count: 3
  slug: timetocargo-com-create-webhook-dto
- name: RemoveShipmentsResponseDto
  property_count: 4
  slug: timetocargo-com-remove-shipments-response-dto
- name: TrackByDocumentOrContainerResponseDto
  property_count: 5
  slug: timetocargo-com-track-by-document-or-container-response-dto
- name: UpdateWebhookDto
  property_count: 4
  slug: timetocargo-com-update-webhook-dto
- name: WebhookNotification
  property_count: 11
  slug: timetocargo-com-webhook-notification
- name: Webhook
  property_count: 7
  slug: timetocargo-com-webhook
jsonld:
- class_count: 70
  name: Timetocargo Com Context
  property_count: 121
  slug: timetocargo-com-context
layout: provider
modified: '2026-12-09'
name: TimeToCargo
nav: Providers
network: true
overview: 'TimeToCargo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Companies API, Shipments API, Tracking API, and 3 more. Tagged areas include Company, Logistics, Container Tracking, and Freight Visibility.


  The TimeToCargo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TimeToCargo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: TimeToCargo API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: timetocargo-com-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 78.8
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TimeToCargo Authentication
  slug: timetocargo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TimeToCargo Domain Security
  slug: timetocargo-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: timetocargo-com-create-and-test-webhook
  slug: timetocargo-com-create-and-test-webhook
  url: https://artifacts.apis.io/timetocargo-com/skills/timetocargo-com-create-and-test-webhook.md
- name: timetocargo-com-tracking-batch
  slug: timetocargo-com-tracking-batch
  url: https://artifacts.apis.io/timetocargo-com/skills/timetocargo-com-tracking-batch.md
slug: timetocargo-com
tags:
- Company
- Logistics
- Container Tracking
- Freight Visibility
website: https://timetocargo.com
---
