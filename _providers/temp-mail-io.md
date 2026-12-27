---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Temporary email API
  name: Temp Mail API
  slug: temp-mail-api
- baseURL: https://api.temp-mail.io
  baseurl_source: declared
  description: Temp Mail API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Temp Mail API
  slug: temp-mail-io-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/temp-mail-io/rules/temp-mail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/temp-mail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/temp-mail-io/json-ld/temp-mail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/temp-mail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/temp-mail-io/vocabulary/temp-mail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/temp-mail-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/temp-mail-io/data-model/temp-mail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/temp-mail-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/temp-mail-io/authentication/temp-mail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temp-mail-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/temp-mail-io/conformance/temp-mail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/temp-mail-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/temp-mail-io/well-known/temp-mail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/temp-mail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/temp-mail-io/hosts/temp-mail-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/temp-mail-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/temp-mail-io/vendors/temp-mail-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/temp-mail-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/temp-mail-io/packages/temp-mail-io-packages.yml
  title: ''
  type: SDKs
  url: packages/temp-mail-io-packages.yml
- group: build
  href: https://artifacts.apis.io/temp-mail-io/packages/temp-mail-io-packages.yml
  title: ''
  type: Packages
  url: packages/temp-mail-io-packages.yml
- group: start
  title: ''
  type: Login
  url: https://temp-mail.io/en/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.temp-mail.io/en
- group: auth
  href: https://artifacts.apis.io/temp-mail-io/security/temp-mail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temp-mail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://temp-mail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.temp-mail.io/
- group: docs
  title: ''
  type: APIReference
  url: https://temp-mail.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://temp-mail.io/en
- group: operate
  title: ''
  type: Support
  url: https://temp-mail.io/help
- group: company
  title: ''
  type: Blog
  url: https://temp-mail.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/temp-mail-io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://temp-mail.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://temp-mail.io/privacy-policy
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation lists a Base URL but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://docs.temp-mail.io/docs/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Temp Mail provides disposable temporary email addresses that protect user privacy and prevent spam. Users can instantly generate anonymous inboxes without registration, use them for sign‑ups, testing, or automation, and optionally extend or customize domains. The service offers a free tier, premium features, browser extensions, mobile apps, and an API for developers to integrate temporary email functionality into their applications.
image: https://temp-mail.io/open-graph.png
json_schemas:
- name: DeleteV1EmailsEmailResponse
  property_count: 3
  slug: temp-mail-io-delete-v1-emails-email-response
- name: GetV1DomainsResponse
  property_count: 2
  slug: temp-mail-io-get-v1-domains-response
- name: GetV1MessagesA48B927E3A2442FfA748D516E5474F85AttachmentsB59C
  property_count: 2
  slug: temp-mail-io-get-v1-messages-a48-b927-e3-a2442-ff-a748-d516-e5474-f85-attachments-b59-c
- name: GetV1MessagesA48B927E3A2442FfA748D516E5474F85SourceResponse
  property_count: 2
  slug: temp-mail-io-get-v1-messages-a48-b927-e3-a2442-ff-a748-d516-e5474-f85-source-response
- name: GetV1MessagesIdResponse
  property_count: 3
  slug: temp-mail-io-get-v1-messages-id-response
- name: GetV1RateLimitResponse
  property_count: 2
  slug: temp-mail-io-get-v1-rate-limit-response
- name: PostV1EmailsResponse
  property_count: 2
  slug: temp-mail-io-post-v1-emails-response
jsonld:
- class_count: 6
  name: Temp Mail Io Context
  property_count: 4
  slug: temp-mail-io-context
layout: provider
modified: '2026-11-26'
name: Temp Mail
nav: Providers
network: true
overview: 'Temp Mail is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Privacy, Disposable, and Services.


  The Temp Mail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Temp Mail''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Temp Mail API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: temp-mail-io-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 35.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 26.7
    developer_ergonomics: 62.8
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 36.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Temp Mail Authentication
  slug: temp-mail-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Temp Mail Domain Security
  slug: temp-mail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: temp-mail-io
tags:
- Email
- Privacy
- Disposable
- Services
website: https://temp-mail.io/
---
