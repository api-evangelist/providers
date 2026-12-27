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
    auth_clarity: false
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SMS API semplici e complete con esempi e librerie pronte all'uso in diversi linguaggi per invio SMS. Versioni REST, HTTP e SOAP disponibili.
  name: SMS API
  slug: sms-api
- baseURL: https://api.smshosting.it
  baseurl_source: declared
  description: 'SMS Hosting API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: SMS Hosting API
  slug: sms-hosting-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/sms-hosting/vendors/sms-hosting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sms-hosting-vendors.yml
- group: design
  href: https://artifacts.apis.io/sms-hosting/rules/sms-hosting-rules.yml
  title: ''
  type: Spectral
  url: rules/sms-hosting-rules.yml
- group: design
  href: https://artifacts.apis.io/sms-hosting/json-ld/sms-hosting-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sms-hosting-context.jsonld
- group: design
  href: https://artifacts.apis.io/sms-hosting/vocabulary/sms-hosting-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sms-hosting-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sms-hosting/data-model/sms-hosting-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sms-hosting-data-model.yml
- group: design
  href: https://artifacts.apis.io/sms-hosting/conformance/sms-hosting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sms-hosting-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sms-hosting/llms/sms-hosting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sms-hosting-llms.txt
- group: other
  href: https://artifacts.apis.io/sms-hosting/hosts/sms-hosting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sms-hosting-hosts.yml
- group: build
  href: https://artifacts.apis.io/sms-hosting/packages/sms-hosting-packages.yml
  title: ''
  type: SDKs
  url: packages/sms-hosting-packages.yml
- group: build
  href: https://artifacts.apis.io/sms-hosting/packages/sms-hosting-packages.yml
  title: ''
  type: Packages
  url: packages/sms-hosting-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.smshosting.it/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.smshosting.it/sms/signupInit.ic
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smshosting.it/it/privacy-smshosting
- group: company
  title: ''
  type: Blog
  url: https://www.smshosting.it/it/blog
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.smshosting.it/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smshosting
- group: auth
  href: https://artifacts.apis.io/sms-hosting/security/sms-hosting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sms-hosting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smshosting.it/
coverage:
  checked: '2026-11-16'
  detail: Documentation page provides HTML description of the SMS API but no machine‑readable OpenAPI/AsyncAPI/GraphQL contract.
  evidence:
  - status: 200
    url: https://www.smshosting.it/it/sms/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: SMS Hosting provides an integrated communication platform for businesses, offering SMS, RCS, WhatsApp, email, and marketing automation tools. Their services include contact management, landing pages, loyalty cards, bookings, digital coupons, and analytics. The platform targets retailers, hotels, restaurants, NGOs, and public entities, delivering multi‑channel messaging and automation to enhance customer engagement and operational efficiency.
image: https://www.smshosting.it/user/pages/home/strumenti_marketing_platform.png
json_schemas:
- name: GetRestApiVerifyCheckResponse
  property_count: 1
  slug: sms-hosting-get-rest-api-verify-check-response
- name: GetRestApiVerifyCommandResponse
  property_count: 1
  slug: sms-hosting-get-rest-api-verify-command-response
- name: PostRestApiVerifyCommandRequest
  property_count: 2
  slug: sms-hosting-post-rest-api-verify-command-request
- name: PostRestApiVerifyCommandResponse
  property_count: 1
  slug: sms-hosting-post-rest-api-verify-command-response
- name: PostRestApiVerifySendRequest
  property_count: 9
  slug: sms-hosting-post-rest-api-verify-send-request
- name: PostRestApiVerifySendResponse
  property_count: 1
  slug: sms-hosting-post-rest-api-verify-send-response
jsonld:
- class_count: 8
  name: Sms Hosting Context
  property_count: 12
  slug: sms-hosting-context
layout: provider
modified: '2026-11-16'
name: SMS Hosting
nav: Providers
network: true
overview: 'SMS Hosting is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Communications, Messaging, Marketing, SMS, and Multi-Channel.


  The SMS Hosting catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SMS Hosting''s developer surface includes support, signup flow, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: SMS Hosting Plans Pricing
  plan_count: 0
  slug: sms-hosting-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: SMS Hosting API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: sms-hosting-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    base: 26.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMS Hosting Domain Security
  slug: sms-hosting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sms-hosting
tags:
- Communications
- Messaging
- Marketing
- SMS
- Multi-Channel
website: https://smshosting.it/
---
