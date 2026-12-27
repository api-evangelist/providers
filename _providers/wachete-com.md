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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Wachete Agentic Access
  operation_count: 30
  slug: wachete-com-agentic-access
  summary_line: 30 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.wachete.com
  baseurl_source: declared
  description: The data API from Wachete, for data.
  name: Wachete Data API
  slug: wachete-com-data-api
- baseURL: https://api.wachete.com
  baseurl_source: declared
  description: The folder API from Wachete, for folder.
  name: Wachete Folder API
  slug: wachete-com-folder-api
- baseURL: https://api.wachete.com
  baseurl_source: declared
  description: The notification API from Wachete, for notification.
  name: Wachete Notification API
  slug: wachete-com-notification-api
- baseURL: https://api.wachete.com
  baseurl_source: declared
  description: The task API from Wachete, for task.
  name: Wachete Task API
  slug: wachete-com-task-api
- baseURL: https://api.wachete.com
  baseurl_source: declared
  description: The user API from Wachete, for user.
  name: Wachete User API
  slug: wachete-com-user-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/wachete-com/agentic-access/wachete-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wachete-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wachete-com/rules/wachete-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wachete-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wachete-com/json-ld/wachete-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wachete-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wachete-com/vocabulary/wachete-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wachete-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wachete-com/data-model/wachete-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wachete-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wachete-com/conformance/wachete-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wachete-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wachete-com/well-known/wachete-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wachete-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wachete-com/hosts/wachete-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wachete-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.wachete.com/sign-in
- group: auth
  href: https://artifacts.apis.io/wachete-com/security/wachete-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wachete-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wachete.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wachete.com/features
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wachete.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wachete.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wachete.com/privacy-statement
- group: operate
  title: ''
  type: Support
  url: https://www.wachete.com/faq
created: '2026-11-28'
description: Wachete provides web page monitoring and change detection services, allowing users to track changes on any website, receive instant alerts via email, SMS, or chat integrations, and maintain a historical record of page modifications. The platform supports monitoring of price changes, competitor updates, website uptime, defacement detection, and compliance monitoring, with integrations for Zapier, AI assistants, and a public API for developers.
image: https://www.wachete.com/img/share-logo.png
json_schemas:
- name: ApiLoginRequest
  property_count: 3
  slug: wachete-com-api-login-request
- name: ClientAlertContentResponse
  property_count: 6
  slug: wachete-com-client-alert-content-response
- name: ClientFolderContent
  property_count: 4
  slug: wachete-com-client-folder-content
- name: ClientLoginResponse
  property_count: 2
  slug: wachete-com-client-login-response
- name: ClientTask
  property_count: 26
  slug: wachete-com-client-task
- name: Folder
  property_count: 6
  slug: wachete-com-folder
jsonld:
- class_count: 29
  name: Wachete Com Context
  property_count: 67
  slug: wachete-com-context
layout: provider
modified: '2026-11-28'
name: Wachete
nav: Providers
network: true
overview: 'Wachete publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Data API, Folder API, Notification API, and 2 more. Tagged areas include Web Monitoring, Change Detection, and Competitor Monitoring.


  The Wachete catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wachete''s developer surface includes documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Wachete API Rules
  rule_count: 30
  severity_counts:
    error: 27
    hint: 0
    info: 2
    warn: 1
  slug: wachete-com-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 53.7
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
    applies: true
    score: 22.2
security:
- kind: domain-security
  name: Wachete Domain Security
  slug: wachete-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wachete-com
tags:
- Web Monitoring
- Change Detection
- Competitor Monitoring
website: https://wachete.com/
---
