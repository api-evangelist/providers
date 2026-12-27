---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sandbox.ovok.com
  baseurl_source: declared
  description: 'Ovok API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Ovok API
  slug: ovok-api
artifact_total: 13
asyncapis:
- description: ''
  name: Ovok Webhooks
  slug: ovok-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/ovok/plans/ovok-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ovok-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ovok/rules/ovok-rules.yml
  title: ''
  type: Spectral
  url: rules/ovok-rules.yml
- group: design
  href: https://artifacts.apis.io/ovok/json-ld/ovok-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ovok-context.jsonld
- group: design
  href: https://artifacts.apis.io/ovok/vocabulary/ovok-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ovok-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ovok/asyncapi/ovok-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ovok-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ovok/data-model/ovok-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ovok-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ovok/authentication/ovok-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ovok-authentication.yml
- group: design
  href: https://artifacts.apis.io/ovok/conformance/ovok-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ovok-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ovok/llms/ovok-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ovok-llms.txt
- group: agent
  href: https://artifacts.apis.io/ovok/well-known/ovok-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ovok-well-known.yml
- group: other
  href: https://artifacts.apis.io/ovok/hosts/ovok-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ovok-hosts.yml
- group: other
  href: https://artifacts.apis.io/ovok/vendors/ovok-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ovok-vendors.yml
- group: build
  href: https://artifacts.apis.io/ovok/packages/ovok-packages.yml
  title: ''
  type: SDKs
  url: packages/ovok-packages.yml
- group: build
  href: https://artifacts.apis.io/ovok/packages/ovok-packages.yml
  title: ''
  type: Packages
  url: packages/ovok-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://ovok.com/status
- group: start
  title: ''
  type: SignUp
  url: https://ovok.com/auth/register
- group: start
  title: ''
  type: Sandbox
  url: https://ovok.com/console/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ovok.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ovok.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://ovok.com/blog
- group: auth
  href: https://artifacts.apis.io/ovok/security/ovok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovok-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ovok.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ovok.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ovok.com/pricing
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.ovok.com/api/fhir/r4
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Ovok provides a FHIR R4 backend platform enabling digital health applications to store, manage, and exchange clinical data. It offers a comprehensive device catalogue of over 800 medical devices, SDKs for React, TypeScript, and React Native, and supports real-time data transmission for MDR Class IIa evaluation. The service facilitates patient‑eligible vital reading collection, secure FHIR‑based APIs, and integrates with remote patient monitoring workflows.
image: https://www.ovok.com/opengraph-image?0b6cdecc5e1e7710
json_schemas:
- name: GetFhirR4BundleResponse
  property_count: 11
  slug: ovok-get-fhir-r4-bundle-response
- name: PostFhirR4DeviceRequest
  property_count: 34
  slug: ovok-post-fhir-r4-device-request
- name: PostFhirR4GoalRequest
  property_count: 24
  slug: ovok-post-fhir-r4-goal-request
- name: PostFhirR4MediaRequest
  property_count: 30
  slug: ovok-post-fhir-r4-media-request
- name: PostFhirR4PatientPatientIdRequest
  property_count: 3
  slug: ovok-post-fhir-r4-patient-patient-id-request
- name: PostFhirR4PatientRequest
  property_count: 3
  slug: ovok-post-fhir-r4-patient-request
jsonld:
- class_count: 7
  name: Ovok Context
  property_count: 70
  slug: ovok-context
layout: provider
modified: '2026-11-08'
name: Ovok
nav: Providers
network: true
overview: 'Ovok is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, FHIR, Digital Health, and API Platform.


  The Ovok catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ovok''s developer surface includes authentication, signup flow, sandbox, getting-started guide, changelog, engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Ovok Plans Pricing
  plan_count: 4
  slug: ovok-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Ovok API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: ovok-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ovok Authentication
  slug: ovok-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ovok Domain Security
  slug: ovok-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ovok
tags:
- Company
- Healthcare
- FHIR
- Digital Health
- API Platform
website: https://www.ovok.com/
---
