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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Tellescope digital health platform, providing endpoints for analytics, organization, and API key management.
  name: Tellescope API
  slug: tellescope-api-2
- baseURL: https://api.tellescope.com
  baseurl_source: declared
  description: 'Tellescope API as documented publicly: 96 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Tellescope API
  slug: tellescope-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/tellescope/capabilities/tellescope-capability-edges.yml
  title: Tellescope Business Capability Map
  type: CapabilityMap
  url: capabilities/tellescope-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tellescope/rules/tellescope-rules.yml
  title: ''
  type: Spectral
  url: rules/tellescope-rules.yml
- group: design
  href: https://artifacts.apis.io/tellescope/json-ld/tellescope-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tellescope-context.jsonld
- group: design
  href: https://artifacts.apis.io/tellescope/vocabulary/tellescope-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tellescope-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tellescope/data-model/tellescope-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tellescope-data-model.yml
- group: design
  href: https://artifacts.apis.io/tellescope/conformance/tellescope-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tellescope-conformance.yml
- group: other
  href: https://artifacts.apis.io/tellescope/hosts/tellescope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tellescope-hosts.yml
- group: other
  href: https://artifacts.apis.io/tellescope/vendors/tellescope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tellescope-vendors.yml
- group: build
  href: https://artifacts.apis.io/tellescope/packages/tellescope-packages.yml
  title: ''
  type: SDKs
  url: packages/tellescope-packages.yml
- group: build
  href: https://artifacts.apis.io/tellescope/packages/tellescope-packages.yml
  title: ''
  type: Packages
  url: packages/tellescope-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tellescope.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.tellescope.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tellescope.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tellescope
- group: auth
  href: https://artifacts.apis.io/tellescope/security/tellescope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tellescope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tellescope.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tellescope.com/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tellescope.com/api-documentation
- group: company
  title: ''
  type: Blog
  url: https://www.tellescope.com/blog
coverage:
  checked: '2026-11-15'
  detail: Documentation is HTML rendered without a machine‑readable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://docs.tellescope.com/api-documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Tellescope provides a digital health platform for modern healthcare organizations, offering integrated EHR connectivity, patient intake, relationship management, telehealth, workflow automation, and a white‑label telemedicine solution. The platform includes an API‑first architecture enabling developers to build custom integrations, automate scheduling, messaging, and patient engagement while maintaining HIPAA compliance.
image: https://cdn.prod.website-files.com/69579c508f930e64d713456e/695f5a79a29ae5bfdf2274a0_preview-img.png
json_schemas:
- name: PostV1AiConversationsAgentMessageRequest
  property_count: 13
  slug: tellescope-post-v1-ai-conversations-agent-message-request
- name: PostV1AnalyticsFrameRequest
  property_count: 18
  slug: tellescope-post-v1-analytics-frame-request
- name: PostV1AppointmentBookingPageRequest
  property_count: 45
  slug: tellescope-post-v1-appointment-booking-page-request
- name: PostV1AppointmentLocationRequest
  property_count: 15
  slug: tellescope-post-v1-appointment-location-request
- name: PostV1AutomationTriggerRequest
  property_count: 13
  slug: tellescope-post-v1-automation-trigger-request
- name: PostV1AvailabilityBlockRequest
  property_count: 12
  slug: tellescope-post-v1-availability-block-request
jsonld:
- class_count: 94
  name: Tellescope Context
  property_count: 97
  slug: tellescope-context
layout: provider
modified: '2026-11-15'
name: Tellescope
nav: Providers
network: true
overview: 'Tellescope is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Health, Patient Intake, EHR Integration, Telehealth, and Workflow Automation.


  The Tellescope catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tellescope''s developer surface includes documentation, API reference, engineering blog, and 16 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Tellescope API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: tellescope-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 22.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 22.3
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
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tellescope Domain Security
  slug: tellescope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tellescope
tags:
- Digital Health
- Patient Intake
- EHR Integration
- Telehealth
- Workflow Automation
- Healthcare CRM
website: https://www.tellescope.com/
---
