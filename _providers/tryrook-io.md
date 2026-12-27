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
    agentic_access: derived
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: ROOK Agentic Access
  operation_count: 6
  slug: tryrook-io-agentic-access
  summary_line: 6 operations · 5 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.rook-connect.com
  baseurl_source: declared
  description: The Client Uuid API from ROOK — 1 operation(s) for client uuid.
  name: ROOK Client Uuid API
  phrasing_intents:
  - id: post_client_uuid_ROOK_CLIENT_UUID_user_id_USER_ID
    intent: Link a user to a client UUID
    question: How do I associate a user with a client UUID?
  phrasing_ops: 1
  slug: tryrook-io-client-uuid-api
- baseURL: https://api.rook-connect.com
  baseurl_source: declared
  description: The Extraction App API from ROOK — 1 operation(s) for extraction app.
  name: ROOK Extraction App API
  phrasing_intents:
  - id: post_api_v1_extraction_app_binding
    intent: Bind an extraction app to a user
    question: How do I bind an extraction app to a user?
  phrasing_ops: 1
  slug: tryrook-io-extraction-app-api
- baseURL: https://api.rook-connect.com
  baseurl_source: declared
  description: The User Id API from ROOK — 2 operation(s) for user id.
  name: ROOK User Id API
  phrasing_intents:
  - id: get_api_v1_user_id_userId_data_source_dataSource_authorizer
    intent: Check a user's authorization for a data source
    question: Has a user authorized my app to access their data from a given data source?
  - id: post_api_v1_user_id_userId_data_sources_revoke_auth
    intent: Revoke a user's authorization
    question: How do I revoke a user's authorization to my app?
  phrasing_ops: 2
  slug: tryrook-io-user-id-api
- baseURL: https://api.rook-connect.com
  baseurl_source: declared
  description: The User Profile API from ROOK — 1 operation(s) for user profile.
  name: ROOK User Profile API
  phrasing_intents:
  - id: post_api_v2_user_profile
    intent: Create a user profile
    question: How do I create a profile for a new user?
  phrasing_ops: 1
  slug: tryrook-io-user-profile-api
- baseURL: https://api.rook-connect.com
  baseurl_source: declared
  description: The Webhooks API from ROOK — 1 operation(s) for webhooks.
  name: ROOK Webhooks API
  phrasing_intents:
  - id: post_webhooks_rook
    intent: Send a webhook to ROOK
    question: How do I send a webhook to ROOK?
  phrasing_ops: 1
  slug: tryrook-io-webhooks-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/tryrook-io/agentic-access/tryrook-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryrook-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tryrook-io/finops/tryrook-io-finops.yml
  title: ''
  type: FinOps
  url: finops/tryrook-io-finops.yml
- group: auth
  href: https://artifacts.apis.io/tryrook-io/well-known/tryrook-io-rook-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tryrook-io-rook-security.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tryrook.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tryrook.io/docs/rookconnect/quickstart/
- group: commercial
  href: https://artifacts.apis.io/tryrook-io/plans/tryrook-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryrook-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryrook-io/rules/tryrook-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tryrook-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tryrook-io/json-ld/tryrook-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryrook-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryrook-io/vocabulary/tryrook-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryrook-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tryrook-io/data-model/tryrook-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryrook-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tryrook-io/changelog/tryrook-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tryrook-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/tryrook-io/conventions/tryrook-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryrook-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tryrook.io/compliance/
- group: auth
  href: https://artifacts.apis.io/tryrook-io/authentication/tryrook-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryrook-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tryrook-io/conformance/tryrook-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryrook-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryrook-io/llms/tryrook-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryrook-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/tryrook-io/well-known/tryrook-io-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tryrook-io-support-security.txt
- group: agent
  href: https://artifacts.apis.io/tryrook-io/well-known/tryrook-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryrook-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryrook-io/hosts/tryrook-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryrook-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryrook-io/vendors/tryrook-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryrook-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://rook.statuspage.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RookeriesDevelopment
- group: auth
  href: https://artifacts.apis.io/tryrook-io/security/tryrook-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tryrook-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tryrook-io/security/tryrook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryrook-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryrook.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryrook.io
- group: operate
  title: ''
  type: Support
  url: https://tryrook.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://tryrook.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tryrook.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryrook.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryrook.io/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/tryrook-io/terms/tryrook-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tryrook-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tryrook-io/privacy/tryrook-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tryrook-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tryrook-io/compliance/tryrook-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tryrook-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/tryrook-io/eligibility/tryrook-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tryrook-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tryrook-io/ai-preferences/tryrook-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tryrook-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tryrook-io/data-license/tryrook-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tryrook-io-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the documented API reference page.
  evidence:
  - status: 200
    url: https://docs.tryrook.io/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: ROOK provides a unified Health Data API that aggregates data from wearables, medical devices, electronic health records (EHR), and laboratory results. By offering a single integration point, developers can collect, normalize, and analyze health data across thousands of sources without building multiple connectors. The platform supports real‑time streaming, secure data handling, and comprehensive analytics to enable personalized health insights and interoperability for healthcare applications.
finops:
- has_sources: true
  method: derived
  name: ROOK Finops
  primary_unit: seat
  service_category: ''
  slug: tryrook-io-finops
  template: false
image: https://tryrook.io/og-default.png
json_schemas:
- name: GetApiV1UserIdUseridDataSourceDatasourceAuthorizerResponse
  property_count: 3
  slug: tryrook-io-get-api-v1-user-id-userid-data-source-datasource-authorizer-response
- name: PostApiV1ExtractionAppBindingRequest
  property_count: 3
  slug: tryrook-io-post-api-v1-extraction-app-binding-request
- name: PostApiV1ExtractionAppBindingResponse
  property_count: 2
  slug: tryrook-io-post-api-v1-extraction-app-binding-response
- name: PostApiV2UserProfileResponse
  property_count: 2
  slug: tryrook-io-post-api-v2-user-profile-response
- name: PostClientUuidRookClientUuidUserIdUserIdResponse
  property_count: 2
  slug: tryrook-io-post-client-uuid-rook-client-uuid-user-id-user-id-response
jsonld:
- class_count: 5
  name: Tryrook Io Context
  property_count: 12
  slug: tryrook-io-context
layout: provider
modified: '2026-10-13'
name: ROOK
nav: Providers
network: true
overview: 'ROOK is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Client Uuid API, Extraction App API, User Id API, and 2 more. Tagged areas include Health, Data Integration, Wearables, and Healthcare.


  The ROOK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ROOK''s developer surface includes getting-started guide, changelog, authentication, documentation, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: ROOK Plans Pricing
  plan_count: 4
  slug: tryrook-io-plans-pricing
- name: ROOK Price Estimates
  plan_count: 0
  slug: tryrook-io-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ROOK API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: tryrook-io-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.47
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 39.5
    discoverability: 80.4
    operational_transparency: 42.9
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tryrook-io/tryrook-io-2026-11-03T145157.png
security:
- kind: authentication
  name: ROOK Authentication
  slug: tryrook-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ROOK Domain Security
  slug: tryrook-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ROOK Trust Center
  slug: tryrook-io-trust-center
  summary_line: HIPAA, GDPR
slug: tryrook-io
tags:
- Health
- Data Integration
- Wearables
- Healthcare
website: https://www.tryrook.io
---
