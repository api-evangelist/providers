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
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is available at the Zumigo Developer Portal.
  name: Zumigo API
  slug: zumigo-api-2
- description: Zumigo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Zumigo API
  slug: zumigo-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/zumigo/vendors/zumigo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zumigo-vendors.yml
- group: design
  href: https://artifacts.apis.io/zumigo/rules/zumigo-rules.yml
  title: ''
  type: Spectral
  url: rules/zumigo-rules.yml
- group: design
  href: https://artifacts.apis.io/zumigo/json-ld/zumigo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zumigo-context.jsonld
- group: design
  href: https://artifacts.apis.io/zumigo/vocabulary/zumigo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zumigo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zumigo/data-model/zumigo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zumigo-data-model.yml
- group: build
  href: https://artifacts.apis.io/zumigo/cli/zumigo-cli.yml
  title: ''
  type: CLI
  url: cli/zumigo-cli.yml
- group: operate
  href: https://artifacts.apis.io/zumigo/changelog/zumigo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zumigo-changelog.yml
- group: auth
  href: https://artifacts.apis.io/zumigo/authentication/zumigo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zumigo-authentication.yml
- group: design
  href: https://artifacts.apis.io/zumigo/conformance/zumigo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zumigo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zumigo/llms/zumigo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zumigo-llms.txt
- group: other
  href: https://artifacts.apis.io/zumigo/hosts/zumigo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zumigo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zumigo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zumigo.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://zumigo.com/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://zumigo.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://zumigo.com/category/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.zumigo.com/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zumigo.com/
- group: auth
  href: https://artifacts.apis.io/zumigo/security/zumigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zumigo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zumigo.com/
coverage:
  checked: '2026-12-25'
  detail: Developer portal provides documentation but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://developers.zumigo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Zumigo provides a digital identity verification platform that helps businesses prevent fraud by validating user identities in real time. The service offers document verification, biometric checks, and data enrichment to ensure compliance with KYC/AML regulations. It integrates via APIs for seamless onboarding, risk scoring, and continuous monitoring, supporting a range of industries including finance, e‑commerce, and sharing‑economy platforms.
image: https://zumigo.com/wp-content/uploads/2025/09/zumigo-logo-social.jpg
json_schemas:
- name: GetV1ReviewConflictsResponse
  property_count: 2
  slug: zumigo-get-v1-review-conflicts-response
- name: PostV1CreateScriptRequest
  property_count: 4
  slug: zumigo-post-v1-create-script-request
- name: PostV1ManipulateEventRequest
  property_count: 3
  slug: zumigo-post-v1-manipulate-event-request
- name: PostV1ScheduleManipulationRequest
  property_count: 3
  slug: zumigo-post-v1-schedule-manipulation-request
- name: PostV1SetAccessControlRequest
  property_count: 2
  slug: zumigo-post-v1-set-access-control-request
- name: PostV1TriggerExternalManipulationRequest
  property_count: 3
  slug: zumigo-post-v1-trigger-external-manipulation-request
jsonld:
- class_count: 78
  name: Zumigo Context
  property_count: 81
  slug: zumigo-context
layout: provider
modified: '2026-12-25'
name: Zumigo
nav: Providers
network: true
overview: 'Zumigo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity Verification, Fraud Prevention, and KYC.


  The Zumigo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zumigo''s developer surface includes CLI, changelog, authentication, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Zumigo API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: zumigo-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 29.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zumigo Authentication
  slug: zumigo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zumigo Domain Security
  slug: zumigo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zumigo
tags:
- Company
- Identity Verification
- Fraud Prevention
- KYC
website: https://zumigo.com/
---
