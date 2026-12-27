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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Programmatically manage checks and integrations via a RESTful API. Supports creating, updating, pausing, resuming, and deleting checks.
  name: Management API
  slug: management-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The 5Bf66975 D4C7 4Bf5 Bcc8 B8D8A82Ea278 API from Healthchecks.io — 3 operation(s) for 5bf66975 d4c7 4bf5 bcc8 b8d8a82ea278.
  name: Healthchecks.io 5Bf66975 D4C7 4Bf5 Bcc8 B8D8A82Ea278 API
  phrasing_intents:
  - id: get_5bf66975_d4c7_4bf5_bcc8_b8d8a82ea278
    intent: Send a success ping by UUID
    question: How do I tell Healthchecks.io that my cron job finished successfully?
  - id: post_5bf66975_d4c7_4bf5_bcc8_b8d8a82ea278_log
    intent: Send a log message to a check
    question: How do I attach a log message to a check without changing its status?
  - id: get_5bf66975_d4c7_4bf5_bcc8_b8d8a82ea278_5bf66975d4c74bf5bcc8b8d8a82ea278Id
    intent: Report a script's exit status
    question: How do I report my script's exit status to a check?
  phrasing_ops: 3
  slug: healthchecks-io-5bf66975-d4c7-4bf5-bcc8-b8d8a82ea278-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Badges API from Healthchecks.io — 1 operation(s) for badges.
  name: Healthchecks.io Badges API
  phrasing_intents:
  - id: get_api_v3_badges
    intent: List project badges and URLs
    question: What badge URLs exist for each tag in my project?
  phrasing_ops: 1
  slug: healthchecks-io-badges-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Channels API from Healthchecks.io — 1 operation(s) for channels.
  name: Healthchecks.io Channels API
  phrasing_intents:
  - id: get_api_v3_channels
    intent: List integrations
    question: Which integrations are set up for my project?
  phrasing_ops: 1
  slug: healthchecks-io-channels-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Checks API from Healthchecks.io — 10 operation(s) for checks.
  name: Healthchecks.io Checks API
  phrasing_intents:
  - id: post_api_v3_checks
    intent: Create a new uptime check
    question: How do I create a new check to monitor a script or website?
  - id: get_api_v3_checks
    intent: List my checks
    question: Which checks do I have set up?
  - id: postApiV3Checks
    intent: Create a check with a slug
    question: How do I create a check with a custom slug and schedule?
  - id: delete_api_v3_checks_7918b17b_a745_4db1_8575_9d2e07c97f79
    intent: Delete check 7918b17b
    question: Can I permanently delete check 7918b17b?
  - id: post_api_v3_checks_7918b17b_a745_4db1_8575_9d2e07c97f79
    intent: Update check 7918b17b's settings
    question: Can I change the name and tags of check 7918b17b?
  - id: post_api_v3_checks_7918b17b_a745_4db1_8575_9d2e07c97f79_7918b17ba7454db185759d2e
    intent: Pause monitoring of check 7918b17b
    question: Can I temporarily stop monitoring check 7918b17b without deleting it?
  - id: delete_api_v3_checks_uuid
    intent: Delete a check by UUID
    question: How do I delete a check when I only know its UUID?
  - id: post_api_v3_checks_uuid
    intent: Update a check by UUID
    question: How do I change the timeout of a check by UUID?
  phrasing_ops: 14
  slug: healthchecks-io-checks-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Fqood6 F4Mmnucenztu01W API from Healthchecks.io — 3 operation(s) for fqood6 f4mmnucenztu01w.
  name: Healthchecks.io Fqood6 F4Mmnucenztu01W API
  phrasing_intents:
  - id: get_fqOOd6_F4MMNuCEnzTU01w_database_backup
    intent: Ping a database backup check
    question: How do I send a success ping to a database backup check?
  - id: post_fqOOd6_F4MMNuCEnzTU01w_database_backup_log
    intent: Log a message on a database backup check
    question: How do I log a message on a database backup run?
  - id: get_fqOOd6_F4MMNuCEnzTU01w_database_backup_databasebackupid
    intent: Report a backup run's exit status
    question: How do I report that a database backup run failed?
  phrasing_ops: 3
  slug: healthchecks-io-fqood6-f4mmnucenztu01w-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Healthchecks.io API API from Healthchecks.io — 1 operation(s) for healthchecks.io api.
  name: Healthchecks.io Healthchecks.io API
  phrasing_intents:
  - id: get_api_v3_v3id
    intent: Get a v3 API key
    question: How do I look up a v3 API key by its v3id?
  phrasing_ops: 1
  slug: healthchecks-io-healthchecks-io-api-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Status API from Healthchecks.io — 1 operation(s) for status.
  name: Healthchecks.io Status API
  phrasing_intents:
  - id: get_api_v3_status
    intent: Check database connectivity
    question: Is the database connected?
  phrasing_ops: 1
  slug: healthchecks-io-status-api
- baseURL: https://healthchecks.io/api/v3
  baseurl_source: declared
  description: The Your Uuid Here API from Healthchecks.io — 1 operation(s) for your uuid here.
  name: Healthchecks.io Your Uuid Here API
  phrasing_intents:
  - id: get_your_uuid_here
    intent: Get my checks UUID
    question: What is my checks UUID?
  phrasing_ops: 1
  slug: healthchecks-io-your-uuid-here-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/healthchecks-io/capabilities/healthchecks-io-capability-edges.yml
  title: Healthchecks.io Business Capability Map
  type: CapabilityMap
  url: capabilities/healthchecks-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/healthchecks-io/plans/healthchecks-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healthchecks-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/healthchecks-io/rules/healthchecks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/healthchecks-io-rules.yml
- group: design
  href: https://artifacts.apis.io/healthchecks-io/json-ld/healthchecks-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/healthchecks-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/healthchecks-io/vocabulary/healthchecks-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/healthchecks-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/healthchecks-io/data-model/healthchecks-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthchecks-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://healthchecks.io/faq/#bug-bounty
- group: design
  href: https://artifacts.apis.io/healthchecks-io/conformance/healthchecks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthchecks-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/healthchecks-io/well-known/healthchecks-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healthchecks-io-security.txt
- group: agent
  href: https://artifacts.apis.io/healthchecks-io/well-known/healthchecks-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthchecks-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthchecks-io/hosts/healthchecks-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthchecks-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/healthchecks-io/packages/healthchecks-io-packages.yml
  title: ''
  type: SDKs
  url: packages/healthchecks-io-packages.yml
- group: build
  href: https://artifacts.apis.io/healthchecks-io/packages/healthchecks-io-packages.yml
  title: ''
  type: Packages
  url: packages/healthchecks-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthchecks.io/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.healthchecks.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthchecks.io/privacy/
- group: start
  title: ''
  type: Login
  url: https://healthchecks.io/accounts/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healthchecks
- group: auth
  href: https://artifacts.apis.io/healthchecks-io/security/healthchecks-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthchecks-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthchecks-io/security/healthchecks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthchecks-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthchecks.io
- group: docs
  title: ''
  type: Documentation
  url: https://healthchecks.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://healthchecks.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://healthchecks.io/docs/monitoring_cron_jobs/
- group: commercial
  title: ''
  type: Pricing
  url: https://healthchecks.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.healthchecks.io/
- group: operate
  title: ''
  type: Support
  url: https://healthchecks.io/about/
- group: commercial
  href: https://artifacts.apis.io/healthchecks-io/terms/healthchecks-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthchecks-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthchecks-io/privacy/healthchecks-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthchecks-io-privacy-policy.yml
coverage:
  detail: API documentation is HTML pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://healthchecks.io/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Healthchecks.io provides simple, effective cron job and background task monitoring. Users create unique ping URLs for each job, and Healthchecks.io tracks execution, sending alerts via email, Slack, webhooks, and many other integrations when jobs fail to run on schedule. The service offers a free tier for up to 20 checks, detailed dashboards, tagging, and configurable grace periods, supporting integrations with popular platforms like Prometheus, PagerDuty, and GitHub Actions.
finops:
- has_sources: true
  method: derived
  name: Healthchecks.io Finops
  primary_unit: ''
  service_category: ''
  slug: healthchecks-io-finops
  template: true
image: https://healthchecks.io/static/img/twitter-card.jpg
json_schemas:
- name: DeleteApiV3Checks7918B17BA7454Db185759D2E07C97F79Response
  property_count: 29
  slug: healthchecks-io-delete-api-v3-checks7918-b17-ba7454-db185759-d2-e07-c97-f79-response
- name: GetApiV3BadgesResponse
  property_count: 1
  slug: healthchecks-io-get-api-v3-badges-response
- name: GetApiV3ChannelsResponse
  property_count: 1
  slug: healthchecks-io-get-api-v3-channels-response
- name: GetApiV3ChecksUuidResponse
  property_count: 28
  slug: healthchecks-io-get-api-v3-checks-uuid-response
- name: GetApiV3V3IdResponse
  property_count: 1
  slug: healthchecks-io-get-api-v3-v3-id-response
- name: PostApiV3ChecksRequest2
  property_count: 12
  slug: healthchecks-io-post-api-v3-checks-request2
- name: PostApiV3ChecksResponse
  property_count: 29
  slug: healthchecks-io-post-api-v3-checks-response
- name: PostApiV3Checks7918B17BA7454Db185759D2E07C97F79Response
  property_count: 29
  slug: healthchecks-io-post-api-v3-checks7918-b17-ba7454-db185759-d2-e07-c97-f79-response
- name: PostApiV3Checks7918B17BA7454Db185759D2E07C97F797918B17Ba7454
  property_count: 29
  slug: healthchecks-io-post-api-v3-checks7918-b17-ba7454-db185759-d2-e07-c97-f797918-b17-ba7454
- name: PostFqood6F4Mmnucenztu01WDatabaseBackupLogRequest
  property_count: 1
  slug: healthchecks-io-post-fqood6-f4-mmnucenztu01-wdatabase-backup-log-request
- name: Post5Bf66975D4C74Bf5Bcc8B8D8A82Ea278LogRequest
  property_count: 1
  slug: healthchecks-io-post5-bf66975-d4-c74-bf5-bcc8-b8-d8-a82-ea278-log-request
jsonld:
- class_count: 23
  name: Healthchecks Io Context
  property_count: 38
  slug: healthchecks-io-context
layout: provider
modified: '2026-10-13'
name: Healthchecks.io
nav: Providers
network: true
overview: 'Healthchecks.io is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including 5Bf66975 D4C7 4Bf5 Bcc8 B8D8A82Ea278 API, Badges API, Channels API, and 6 more. Tagged areas include Monitoring, Cron, DevOps, Open Source, and Software-as-a-Service.


  The Healthchecks.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Healthchecks.io''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, and 23 more developer resources.'
plans:
- name: Healthchecks.io Plans Pricing
  plan_count: 2
  slug: healthchecks-io-plans-pricing
- name: Healthchecks.io Price Estimates
  plan_count: 0
  slug: healthchecks-io-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Healthchecks.io API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: healthchecks-io-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.82
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 32.8
    developer_ergonomics: 41.9
    discoverability: 82.1
    operational_transparency: 28.6
  previous_composite: 44.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/healthchecks-io/healthchecks-io-2026-11-03T133319.png
security:
- kind: domain-security
  name: Healthchecks.io Domain Security
  slug: healthchecks-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Healthchecks.io Vulnerability Disclosure
  slug: healthchecks-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: healthchecks-io
tags:
- Monitoring
- Cron
- DevOps
- Open Source
- Software-as-a-Service
website: https://healthchecks.io
---
