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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    oss_agent_tooling: true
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Config API from iGrant.io — 8 operation(s) for config.
  name: iGrant.io Config API
  slug: igrant-io-config-api
artifact_total: 12
asyncapis:
- description: ''
  name: Igrant Io Webhooks
  slug: igrant-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/igrant-io/rules/igrant-io-rules.yml
  title: ''
  type: Spectral
  url: rules/igrant-io-rules.yml
- group: design
  href: https://artifacts.apis.io/igrant-io/json-ld/igrant-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/igrant-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/igrant-io/vocabulary/igrant-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/igrant-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/igrant-io/asyncapi/igrant-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/igrant-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/igrant-io/data-model/igrant-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/igrant-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/igrant-io/changelog/igrant-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/igrant-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/igrant-io/conventions/igrant-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/igrant-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/igrant-io/sandbox/igrant-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/igrant-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/igrant-io/authentication/igrant-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/igrant-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/igrant-io/conformance/igrant-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/igrant-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/igrant-io/llms/igrant-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igrant-io-llms.txt
- group: other
  href: https://artifacts.apis.io/igrant-io/hosts/igrant-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/igrant-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/igrant-io/vendors/igrant-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/igrant-io-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://igrant.io/sdk/usecase_sdk/demo-app.html
- group: company
  title: ''
  type: Newsroom
  url: https://igrant.io/news/2.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/L3-iGrant
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.igrant.io/docs/changelog/2026-q3/
- group: auth
  href: https://artifacts.apis.io/igrant-io/security/igrant-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igrant-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igrant.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.igrant.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.igrant.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.igrant.io/docs/developer-apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.igrant.io/docs/get-started/
- group: operate
  title: ''
  type: Support
  url: https://support.igrant.io/
- group: company
  title: ''
  type: Blog
  url: https://igrant.io/news.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://igrant.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://igrant.io/privacy.html
- group: commercial
  href: https://artifacts.apis.io/igrant-io/terms/igrant-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/igrant-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/igrant-io/privacy/igrant-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/igrant-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/igrant-io/eligibility/igrant-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/igrant-io-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/l3-igrant/skills
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://igrant.io/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: iGrant.io provides EU Digital Identity and Business Wallet software, offering a suite of data wallet, data verifier, data pod, and consent management solutions. Built to be eIDAS 2.0‑ready and ISO27001 certified, the platform enables secure, user‑centric authentication and cross‑border data exchange for regulated industries. It supplies APIs for issuers, holders, verifiers, webhooks, and key management, supporting developers with sandbox environments and comprehensive documentation.
image: https://igrant.io/assets/images/favicons/preview.png
json_schemas:
- name: GetV2ConfigWebhooksWebhookidDeliveriesResponse
  property_count: 15
  slug: igrant-io-get-v2-config-webhooks-webhookid-deliveries-response
- name: GetV2ConfigWebhooksWebhookidDeliveryDeliveryidResponse
  property_count: 7
  slug: igrant-io-get-v2-config-webhooks-webhookid-delivery-deliveryid-response
- name: PostV2ConfigWebhookRequest
  property_count: 9
  slug: igrant-io-post-v2-config-webhook-request
- name: PostV2ConfigWebhookResponse
  property_count: 10
  slug: igrant-io-post-v2-config-webhook-response
- name: PutV2ConfigWebhookWebhookidRequest
  property_count: 6
  slug: igrant-io-put-v2-config-webhook-webhookid-request
- name: PutV2ConfigWebhookWebhookidResponse
  property_count: 10
  slug: igrant-io-put-v2-config-webhook-webhookid-response
jsonld:
- class_count: 12
  name: Igrant Io Context
  property_count: 33
  slug: igrant-io-context
layout: provider
modified: '2026-10-15'
name: iGrant.io
nav: Providers
network: true
overview: 'iGrant.io is listed with 1 API on the [APIs.io](https://apis.io/) network: Config API. Tagged areas include Company, Identity, Wallets, and eIDAS.


  The iGrant.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  iGrant.io''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: iGrant.io API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: igrant-io-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 37.1
    developer_ergonomics: 76.0
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 42.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/igrant-io/igrant-io-2026-11-03T133642.png
security:
- kind: authentication
  name: iGrant.io Authentication
  slug: igrant-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iGrant.io Domain Security
  slug: igrant-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: igrant-io
tags:
- Company
- Identity
- Wallets
- eIDAS
website: https://igrant.io/
---
