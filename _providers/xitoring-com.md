---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: half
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
  score: 16.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: API for Xitoring monitoring platform, providing endpoints for server monitoring, alerts, and status pages.
  name: Xitoring API
  slug: xitoring-api
- baseURL: https://api.xitoring.com
  baseurl_source: declared
  description: Xitoring core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Xitoring core API
  slug: core-api
- baseURL: https://api.xitoring.com
  baseurl_source: declared
  description: Xitoring Incidents API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Xitoring Incidents API
  slug: incidents-api
- baseURL: https://api.xitoring.com
  baseurl_source: declared
  description: Xitoring On-Call API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Xitoring On-Call API
  slug: on-call-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/xitoring-com/capabilities/xitoring-com-capability-edges.yml
  title: Xitoring Business Capability Map
  type: CapabilityMap
  url: capabilities/xitoring-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/xitoring-com/plans/xitoring-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xitoring-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xitoring-com/rules/xitoring-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xitoring-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xitoring-com/json-ld/xitoring-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xitoring-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xitoring-com/vocabulary/xitoring-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xitoring-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xitoring-com/data-model/xitoring-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xitoring-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/xitoring-com/cli/xitoring-com-cli.yml
  title: ''
  type: CLI
  url: cli/xitoring-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/xitoring-com/changelog/xitoring-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xitoring-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/xitoring-com/security/xitoring-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xitoring-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xitoring-com/authentication/xitoring-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xitoring-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/xitoring-com/conformance/xitoring-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xitoring-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xitoring-com/llms/xitoring-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xitoring-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/xitoring-com/well-known/xitoring-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xitoring-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/xitoring-com/well-known/xitoring-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xitoring-com-security.txt
- group: auth
  href: https://artifacts.apis.io/xitoring-com/well-known/xitoring-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xitoring-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/xitoring-com/well-known/xitoring-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xitoring-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xitoring-com/hosts/xitoring-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xitoring-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xitoring-com/vendors/xitoring-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xitoring-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xitoring.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xitoring.com/ui/
- group: start
  title: ''
  type: SignUp
  url: https://app.xitoring.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xitoring.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://xitoring.com/docs/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://xitoring.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/xitoring-com/security/xitoring-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xitoring-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xitoring-com/security/xitoring-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xitoring-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xitoring.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.xitoring.com/
- group: docs
  title: ''
  type: Documentation
  url: https://xitoring.com/api-monitoring
- group: commercial
  title: ''
  type: Pricing
  url: https://xitoring.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://xitoring.com/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.xitoring.com/mcp
  - status: 401
    url: https://status.xitoring.com/mcp
  - status: 200
    url: https://xitoring.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Xitoring provides an all‑in‑one server and uptime monitoring platform that combines infrastructure health checks, incident management, and public status pages. It supports over 30 integrations, offers 1‑minute monitoring intervals, and includes features such as API monitoring, heartbeat alerts, SSL and domain expiry checks, and AI‑driven anomaly detection. The service targets DevOps teams, SaaS providers, and enterprises seeking reliable, customizable monitoring and alerting solutions.
image: https://xitoring.com/opengraph-image.jpg
json_schemas:
- name: DeleteApiV2IncidentsIdAcknowledgeResponse
  property_count: 5
  slug: xitoring-com-delete-api-v2-incidents-id-acknowledge-response
- name: DeleteApiV2IncidentsIdSnoozeResponse
  property_count: 5
  slug: xitoring-com-delete-api-v2-incidents-id-snooze-response
- name: GetApiV2OncallNowResponse
  property_count: 7
  slug: xitoring-com-get-api-v2-oncall-now-response
- name: GetMySettingsResponse
  property_count: 2
  slug: xitoring-com-get-my-settings-response
- name: GetV1AccountResponse
  property_count: 2
  slug: xitoring-com-get-v1-account-response
- name: PostApiV2IncidentsAcknowledgeRequest
  property_count: 1
  slug: xitoring-com-post-api-v2-incidents-acknowledge-request
- name: PostApiV2IncidentsIdAcknowledgeResponse
  property_count: 8
  slug: xitoring-com-post-api-v2-incidents-id-acknowledge-response
- name: PostApiV2IncidentsIdSnoozeRequest
  property_count: 1
  slug: xitoring-com-post-api-v2-incidents-id-snooze-request
- name: PostApiV2IncidentsIdSnoozeResponse
  property_count: 8
  slug: xitoring-com-post-api-v2-incidents-id-snooze-response
- name: PostSchedulesIdCoverRequestsRequest
  property_count: 3
  slug: xitoring-com-post-schedules-id-cover-requests-request
- name: PostSchedulesIdHolidaysRequest
  property_count: 2
  slug: xitoring-com-post-schedules-id-holidays-request
- name: PostSchedulesIdOverridesRequest
  property_count: 4
  slug: xitoring-com-post-schedules-id-overrides-request
- name: PostSchedulesRequest
  property_count: 3
  slug: xitoring-com-post-schedules-request
- name: PostV1ChecksRequest
  property_count: 2
  slug: xitoring-com-post-v1-checks-request
- name: PostV1IncidentsRequest
  property_count: 2
  slug: xitoring-com-post-v1-incidents-request
- name: PutMySettingsRequest
  property_count: 1
  slug: xitoring-com-put-my-settings-request
jsonld:
- class_count: 20
  name: Xitoring Com Context
  property_count: 37
  slug: xitoring-com-context
layout: provider
modified: '2026-11-28'
name: Xitoring
nav: Providers
network: true
overview: 'Xitoring is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, Incidents API, On-Call API, and 1 more. Tagged areas include Monitoring, DevOps, Software-as-a-Service, Infrastructure, and Uptime.


  The Xitoring catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xitoring''s developer surface includes CLI, changelog, authentication, signup flow, getting-started guide, documentation, pricing, and 24 more developer resources.'
plans:
- name: Xitoring Plans Pricing
  plan_count: 5
  slug: xitoring-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Xitoring API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: xitoring-com-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 47.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.02
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.7
    developer_ergonomics: 53.5
    discoverability: 80.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Xitoring Authentication
  slug: xitoring-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Xitoring Domain Security
  slug: xitoring-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Xitoring Vulnerability Disclosure
  slug: xitoring-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xitoring-com
tags:
- Monitoring
- DevOps
- Software-as-a-Service
- Infrastructure
- Uptime
- Company
website: https://xitoring.com/
---
