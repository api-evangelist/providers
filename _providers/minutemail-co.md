---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for creating temporary mailboxes, retrieving messages, and managing accounts. Documentation at docs.minutemail.co/api/getting-started/.
  name: MinuteMail API
  slug: minutemail-api
- baseURL: https://api.minutemail.co
  baseurl_source: declared
  description: 'MinuteMail API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MinuteMail API
  slug: minutemail-co-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/minutemail-co/plans/minutemail-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minutemail-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minutemail-co/rules/minutemail-co-rules.yml
  title: ''
  type: Spectral
  url: rules/minutemail-co-rules.yml
- group: design
  href: https://artifacts.apis.io/minutemail-co/json-ld/minutemail-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minutemail-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/minutemail-co/vocabulary/minutemail-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minutemail-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minutemail-co/data-model/minutemail-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minutemail-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/minutemail-co/authentication/minutemail-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minutemail-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/minutemail-co/conformance/minutemail-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minutemail-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/minutemail-co/hosts/minutemail-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minutemail-co-hosts.yml
- group: auth
  href: https://artifacts.apis.io/minutemail-co/security/minutemail-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minutemail-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minutemail.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.minutemail.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://minutemail.co/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.minutemail.co/mcp/getting-started/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minutemail.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minutemail.co/terms-of-service
created: '2026-11-18'
description: MinuteMail provides a test framework for email and authentication flows, offering isolated mailboxes, mock OAuth identity provider, and a REST API with SDKs. Users can generate temporary email addresses, automate verification steps, and integrate with CI pipelines. The platform includes a web UI, Python SDK, and MCP Server for AI-driven testing, supporting configurable TTLs, real‑time SSE delivery, and full message lifecycle tracking. Pricing plans cater to various usage levels, and comprehensive documentation is available.
image: https://minutemail.co/og-image.png
json_schemas:
- name: GetV1MailboxesMailboxidMailsMailidAttachmentsAttachmentidRes
  property_count: 10
  slug: minutemail-co-get-v1-mailboxes-mailboxid-mails-mailid-attachments-attachmentid-res
- name: GetV1MailboxesMailboxidMailsMailidAttachmentsResponse
  property_count: 9
  slug: minutemail-co-get-v1-mailboxes-mailboxid-mails-mailid-attachments-response
- name: GetV1MailboxesMailboxidMailsMailidResponse
  property_count: 11
  slug: minutemail-co-get-v1-mailboxes-mailboxid-mails-mailid-response
- name: GetV1MailboxesMailboxidMailsResponse
  property_count: 11
  slug: minutemail-co-get-v1-mailboxes-mailboxid-mails-response
- name: GetV1MailboxesMailboxidResponse
  property_count: 11
  slug: minutemail-co-get-v1-mailboxes-mailboxid-response
- name: PostV1ArchivedMailboxesArchivedmailboxidReactivateResponse
  property_count: 11
  slug: minutemail-co-post-v1-archived-mailboxes-archivedmailboxid-reactivate-response
jsonld:
- class_count: 18
  name: Minutemail Co Context
  property_count: 54
  slug: minutemail-co-context
layout: provider
modified: '2026-11-18'
name: MinuteMail
nav: Providers
network: true
overview: 'MinuteMail is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email Testing, Auth Testing, Mock OAuth, REST API, and SDK.


  The MinuteMail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MinuteMail''s developer surface includes authentication, documentation, pricing, getting-started guide, and 11 more developer resources.'
plans:
- name: MinuteMail Plans Pricing
  plan_count: 8
  slug: minutemail-co-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: MinuteMail API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: minutemail-co-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 32.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MinuteMail Authentication
  slug: minutemail-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MinuteMail Domain Security
  slug: minutemail-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: minutemail-co
tags:
- Email Testing
- Auth Testing
- Mock OAuth
- REST API
- SDK
- MCP Server
- Ephemeral Mailboxes
website: https://minutemail.co/
---
