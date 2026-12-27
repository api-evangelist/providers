---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://rec.screenbrowser.com
  baseurl_source: declared
  description: 'Screen Browser API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Screen Browser API
  slug: screenbrowser-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Screenbrowser Com Webhooks
  slug: screenbrowser-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/screenbrowser-com/plans/screenbrowser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenbrowser-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenbrowser-com/rules/screenbrowser-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screenbrowser-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screenbrowser-com/json-ld/screenbrowser-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screenbrowser-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/screenbrowser-com/vocabulary/screenbrowser-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenbrowser-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/screenbrowser-com/asyncapi/screenbrowser-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/screenbrowser-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/screenbrowser-com/data-model/screenbrowser-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screenbrowser-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/screenbrowser-com/changelog/screenbrowser-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/screenbrowser-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/screenbrowser-com/conformance/screenbrowser-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenbrowser-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screenbrowser-com/llms/screenbrowser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenbrowser-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenbrowser-com/well-known/screenbrowser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenbrowser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenbrowser-com/hosts/screenbrowser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenbrowser-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenbrowser-com/vendors/screenbrowser-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenbrowser-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://rec.screenbrowser.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://screenbrowser.com/changelog/
- group: auth
  href: https://artifacts.apis.io/screenbrowser-com/security/screenbrowser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenbrowser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenbrowser.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenbrowser.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://screenbrowser.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://screenbrowser.com/guides/getting-started-video/
- group: commercial
  title: ''
  type: Pricing
  url: https://screenbrowser.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://screenbrowser.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenbrowser.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenbrowser.com/legal/privacy/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://screenbrowser.com/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Screen Browser provides an AI-powered platform that automatically records demo videos of web applications. Users supply their app URL, and the service captures a walkthrough with voiceover, generating a polished video that updates when the app changes. It supports staging environments, custom ElevenLabs voices, and offers a free tier of 10 minutes per month, with paid plans for additional usage. The platform targets developers and product teams seeking to create quick, high‑quality demos without manual recording.
image: https://screenbrowser.com/assets/img/og-default-cursor-loop.png
json_schemas:
- name: PatchApiV1ProjectsRequest
  property_count: 1
  slug: screenbrowser-com-patch-api-v1-projects-request
- name: PostApiV1ProjectsProjectAttestRequest
  property_count: 1
  slug: screenbrowser-com-post-api-v1-projects-project-attest-request
- name: PostApiV1ProjectsRequest
  property_count: 4
  slug: screenbrowser-com-post-api-v1-projects-request
- name: PutApiV1BrandKitRequest
  property_count: 12
  slug: screenbrowser-com-put-api-v1-brand-kit-request
- name: PutApiV1ProjectsProjectGuidesMainRequest
  property_count: 2
  slug: screenbrowser-com-put-api-v1-projects-project-guides-main-request
- name: PutApiV1ProjectsProjectVarsRequest
  property_count: 1
  slug: screenbrowser-com-put-api-v1-projects-project-vars-request
jsonld:
- class_count: 15
  name: Screenbrowser Com Context
  property_count: 26
  slug: screenbrowser-com-context
layout: provider
modified: '2026-11-23'
name: Screen Browser
nav: Providers
network: true
overview: 'Screen Browser is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Demo, Automation, and Software-as-a-Service.


  The Screen Browser catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Screen Browser''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: Screen Browser Plans Pricing
  plan_count: 4
  slug: screenbrowser-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Screen Browser API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: screenbrowser-com-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 40.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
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
security:
- kind: domain-security
  name: Screen Browser Domain Security
  slug: screenbrowser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: screenbrowser-com
tags:
- Artificial Intelligence
- Video
- Demo
- Automation
- Software-as-a-Service
website: https://screenbrowser.com/
---
