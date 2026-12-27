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
api_count: 1
apis:
- baseURL: https://api.intelepeer.com
  baseurl_source: declared
  description: IntelePeer API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: IntelePeer API
  slug: intelepeer-4-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/intelepeer-4/capabilities/intelepeer-4-capability-edges.yml
  title: IntelePeer Business Capability Map
  type: CapabilityMap
  url: capabilities/intelepeer-4-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/intelepeer-4/rules/intelepeer-4-rules.yml
  title: ''
  type: Spectral
  url: rules/intelepeer-4-rules.yml
- group: design
  href: https://artifacts.apis.io/intelepeer-4/json-ld/intelepeer-4-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intelepeer-4-context.jsonld
- group: design
  href: https://artifacts.apis.io/intelepeer-4/vocabulary/intelepeer-4-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intelepeer-4-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intelepeer-4/data-model/intelepeer-4-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intelepeer-4-data-model.yml
- group: operate
  href: https://artifacts.apis.io/intelepeer-4/changelog/intelepeer-4-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intelepeer-4-changelog.yml
- group: auth
  href: https://artifacts.apis.io/intelepeer-4/authentication/intelepeer-4-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intelepeer-4-authentication.yml
- group: design
  href: https://artifacts.apis.io/intelepeer-4/conformance/intelepeer-4-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intelepeer-4-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intelepeer-4/llms/intelepeer-4-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intelepeer-4-llms.txt
- group: other
  href: https://artifacts.apis.io/intelepeer-4/hosts/intelepeer-4-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelepeer-4-hosts.yml
- group: other
  href: https://artifacts.apis.io/intelepeer-4/vendors/intelepeer-4-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intelepeer-4-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://intelepeer.ai/log-in
- group: other
  title: ''
  type: Leadership
  url: https://intelepeer.ai/about-us/leadership
- group: auth
  href: https://artifacts.apis.io/intelepeer-4/security/intelepeer-4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelepeer-4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intelepeer.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intelepeer.com/Atmosphere/Content/Home.htm
- group: docs
  title: ''
  type: APIReference
  url: https://docs.intelepeer.com/Atmosphere/Content/Home.htm
- group: company
  title: ''
  type: Blog
  url: https://intelepeer.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://intelepeer.ai/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intelepeer.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intelepeer.ai/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.intelepeer.ai/
coverage:
  checked: '2026-12-04'
  detail: Documentation pages are rendered HTML and no machine‑readable OpenAPI/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.intelepeer.com/Atmosphere/Content/Home.htm
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: IntelePeer provides a cloud communications platform that enables enterprises to build, deploy, and manage voice, messaging, and AI‑driven conversational experiences. The company offers APIs for call control, messaging, contact center automation, and analytics, targeting sectors such as healthcare, retail, education, and financial services. IntelePeer’s solutions focus on reducing operational costs, improving customer engagement, and delivering scalable, secure communications infrastructure across multiple channels.
image: https://intelepeer.ai/wp-content/uploads/annabelle-thumbnail.jpg
json_schemas:
- name: GetRestV4MyDidSmsWebhookResponse
  property_count: 4
  slug: intelepeer-4-get-rest-v4-my-did-sms-webhook-response
- name: PostAppsV2Agent68A4E8F6C18186Ec89F514BbResponseResponse
  property_count: 9
  slug: intelepeer-4-post-apps-v2-agent68-a4-e8-f6-c18186-ec89-f514-bb-response-response
- name: PostRestV4AppSmsMdrResponse
  property_count: 3
  slug: intelepeer-4-post-rest-v4-app-sms-mdr-response
- name: PostRestV4AppSmsSendRequest
  property_count: 8
  slug: intelepeer-4-post-rest-v4-app-sms-send-request
- name: PostRestV4AppSmsSendResponse
  property_count: 4
  slug: intelepeer-4-post-rest-v4-app-sms-send-response
- name: PostRestV4MyDidSmsWebhookResponse
  property_count: 4
  slug: intelepeer-4-post-rest-v4-my-did-sms-webhook-response
jsonld:
- class_count: 17
  name: Intelepeer 4 Context
  property_count: 33
  slug: intelepeer-4-context
layout: provider
modified: '2026-12-04'
name: IntelePeer
nav: Providers
network: true
overview: 'IntelePeer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Cloud, and Enterprise.


  The IntelePeer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IntelePeer''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, getting-started guide, and 16 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: IntelePeer API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 1
  slug: intelepeer-4-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 33.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.09
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intelepeer-4/intelepeer-4-2026-12-08T220900.png
security:
- kind: authentication
  name: IntelePeer Authentication
  slug: intelepeer-4-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: IntelePeer Domain Security
  slug: intelepeer-4-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intelepeer-4
tags:
- Company
- Communications
- Cloud
- Enterprise
website: https://intelepeer.ai/
---
