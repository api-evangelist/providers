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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fixture Email provides a developer API documented at the Docs page.
  name: Fixture Email API
  slug: fixture-email-api-2
- baseURL: https://send.fixture.email
  baseurl_source: declared
  description: 'Fixture Email API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fixture Email API
  slug: fixture-email-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/fixture-email/rules/fixture-email-rules.yml
  title: ''
  type: Spectral
  url: rules/fixture-email-rules.yml
- group: design
  href: https://artifacts.apis.io/fixture-email/json-ld/fixture-email-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixture-email-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixture-email/vocabulary/fixture-email-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixture-email-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fixture-email/data-model/fixture-email-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixture-email-data-model.yml
- group: design
  href: https://artifacts.apis.io/fixture-email/conformance/fixture-email-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixture-email-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixture-email/llms/fixture-email-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixture-email-llms.txt
- group: agent
  href: https://artifacts.apis.io/fixture-email/well-known/fixture-email-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixture-email-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixture-email/hosts/fixture-email-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixture-email-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixture-email/vendors/fixture-email-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixture-email-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://fixture.email/login
- group: auth
  href: https://artifacts.apis.io/fixture-email/security/fixture-email-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixture-email-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixture.email/
- group: docs
  title: ''
  type: Documentation
  url: https://fixture.email/docs
- group: company
  title: ''
  type: Blog
  url: https://fixture.email/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixture.email/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixture.email/privacy
coverage:
  checked: '2026-11-08'
  detail: API endpoints require authentication and return 401 for OpenAPI and GraphQL probes.
  evidence:
  - status: 0
    url: https://api.fixture.email/openapi.json
  - status: 401
    url: https://fixture.email/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-08'
description: Fixture Email provides a platform for testing email integrations. It offers real inboxes that can send and receive actual email, enabling end‑to‑end testing of email workflows. The service is AI‑native, allowing coding agents to automatically create, manage, and assert on email messages without manual setup. It aims to replace traditional email testing services with a developer‑friendly API and extensive tooling for automated test suites.
image: https://fixture.email/og-card.png
json_schemas:
- name: GetApiCallbacksResponse
  property_count: 1
  slug: fixture-email-get-api-callbacks-response
- name: GetApiMailboxesMailboxCancelCleanupResponse
  property_count: 1
  slug: fixture-email-get-api-mailboxes-mailbox-cancel-cleanup-response
- name: GetApiMailboxesMailboxEnableResponse
  property_count: 2
  slug: fixture-email-get-api-mailboxes-mailbox-enable-response
- name: GetApiMailboxesMailboxResponse
  property_count: 3
  slug: fixture-email-get-api-mailboxes-mailbox-response
- name: PostApiAttachmentsUploadResponse
  property_count: 1
  slug: fixture-email-post-api-attachments-upload-response
- name: PostApiSendRequest
  property_count: 3
  slug: fixture-email-post-api-send-request
jsonld:
- class_count: 7
  name: Fixture Email Context
  property_count: 10
  slug: fixture-email-context
layout: provider
modified: '2026-11-08'
name: Fixture Email
nav: Providers
network: true
overview: 'Fixture Email is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Testing, and Artificial Intelligence.


  The Fixture Email catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fixture Email''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Fixture Email API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: fixture-email-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixture-email/fixture-email-2026-12-08T205737.png
security:
- kind: domain-security
  name: Fixture Email Domain Security
  slug: fixture-email-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fixture-email
tags:
- Company
- Email
- Testing
- Artificial Intelligence
website: https://fixture.email/
---
