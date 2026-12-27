---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Core REST API for managing users, groups, modules, learner details, and reporting within the Mindtickle revenue productivity platform. Supports SCIM-based user provisioning and returns JSON responses.
  name: Mindtickle REST API
  slug: mindtickle-rest-api
- description: GraphQL public API providing programmatic access to call recordings, transcriptions, coaching scores, and conversation intelligence data from the Mindtickle Call AI platform. Authenticated via OAuth 2
  name: Mindtickle Call AI Public API
  slug: mindtickle-call-ai-graphql-api
- baseURL: https://api.mindtickle.com
  baseurl_source: declared
  description: The Assethub API from Mindtickle — 4 operation(s) for assethub.
  name: Mindtickle Assethub API
  phrasing_intents:
  - id: post_api_assethub_v2_assets_async
    intent: Create assets in Asset Hub asynchronously
    question: How do I bulk-create assets in Asset Hub from files in Content Center?
  - id: get_api_assethub_v2_assets_async_executionId
    intent: Check an asynchronous asset creation job
    question: Has my bulk asset creation job finished?
  - id: post_api_assethub_v2_hub
    intent: Create an Asset Hub hub
    question: How do I create a new hub in Asset Hub?
  - id: post_api_assethub_v2_hub_hubId_users_manage
    intent: Share or revoke access to a restricted hub
    question: How do I give a specific user access to a restricted hub?
  phrasing_ops: 4
  slug: mindtickle-assethub-api
- baseURL: https://api.mindtickle.com
  baseurl_source: declared
  description: The Public API from Mindtickle — 1 operation(s) for public.
  name: Mindtickle Public API
  phrasing_intents:
  - id: post_public_graphapi
    intent: Run a GraphQL query against the public API
    question: Can I run a GraphQL query against the public API?
  phrasing_ops: 1
  slug: mindtickle-public-api
- baseURL: https://api.mindtickle.com
  baseurl_source: declared
  description: The Reports API from Mindtickle — 1 operation(s) for reports.
  name: Mindtickle Reports API
  phrasing_intents:
  - id: put_reports_reportid_annual_pdf
    intent: Generate an annual PDF report
    question: How do I generate a PDF of my annual report?
  phrasing_ops: 1
  slug: mindtickle-reports-api
- baseURL: https://api.mindtickle.com
  baseurl_source: declared
  description: The Services API from Mindtickle — 4 operation(s) for services.
  name: Mindtickle Services API
  phrasing_intents:
  - id: post_services_data_auth_token
    intent: Get a bearer token for the data service
    question: How do I exchange my credentials for a bearer token to use the data service?
  - id: get_services_data_v1_0_content_management_executionId
    intent: Check a content management job
    question: Has my content management job finished?
  - id: get_services_data_v1_0_content_upload_url
    intent: Get a URL to upload content
    question: How do I get a signed upload URL for a file?
  - id: post_services_data_v1_0_content_contentid
    intent: Upload content to the data service
    question: How do I upload content to the data service?
  phrasing_ops: 4
  slug: mindtickle-services-api
artifact_total: 26
common:
- group: design
  href: https://artifacts.apis.io/mindtickle/rules/mindtickle-rules.yml
  title: ''
  type: Spectral
  url: rules/mindtickle-rules.yml
- group: design
  href: https://artifacts.apis.io/mindtickle/json-ld/mindtickle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mindtickle-context.jsonld
- group: design
  href: https://artifacts.apis.io/mindtickle/vocabulary/mindtickle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mindtickle-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/mindtickle/lifecycle/mindtickle-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mindtickle-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/mindtickle/hosts/mindtickle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindtickle-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindtickle/vendors/mindtickle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mindtickle-vendors.yml
- group: build
  href: https://artifacts.apis.io/mindtickle/packages/mindtickle-packages.yml
  title: ''
  type: SDKs
  url: packages/mindtickle-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mindtickle.com/solutions/sales-onboarding-tools-software/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mindtickle.com/platform/
- group: auth
  href: https://artifacts.apis.io/mindtickle/security/mindtickle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mindtickle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mindtickle/security/mindtickle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindtickle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindtickle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mindtickle.com/platform/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.mindtickle.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.mindtickle.com/news/
- group: operate
  title: ''
  type: Status
  url: https://status.mindtickle.com
- group: start
  title: ''
  type: Login
  url: https://app.mindtickle.com/
- group: operate
  title: ''
  type: Support
  url: https://help.mindtickle.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.mindtickle.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mindtickle.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mindtickle.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://www.mindtickle.com/security/policy/
- group: build
  title: ''
  type: IntegrationPlatform
  url: https://www.mindtickle.com/platform/integrations/
- group: other
  title: ''
  type: Salesforce
  url: https://www.mindtickle.com/platform-integrations-salesforce/
- group: commercial
  href: https://artifacts.apis.io/mindtickle/plans/mindtickle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindtickle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mindtickle/rate-limits/mindtickle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mindtickle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mindtickle/finops/mindtickle-finops.yml
  title: ''
  type: FinOps
  url: finops/mindtickle-finops.yml
- group: agent
  href: https://artifacts.apis.io/mindtickle/llms/mindtickle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindtickle-llms.txt
- group: agent
  href: https://artifacts.apis.io/mindtickle/well-known/mindtickle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindtickle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mindtickle/authentication/mindtickle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mindtickle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mindtickle/scopes/mindtickle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mindtickle-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mindtickle/security/mindtickle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mindtickle-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mindtickle/lifecycle/mindtickle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mindtickle-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mindtickle.com/
- group: operate
  title: ''
  type: SLA
  url: https://www.mindtickle.com/service-level-agreement/
- group: design
  href: https://artifacts.apis.io/mindtickle/conformance/mindtickle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mindtickle-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mindtickle.com/compliance/
- group: design
  href: https://artifacts.apis.io/mindtickle/conventions/mindtickle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mindtickle-conventions.yml
- group: build
  href: https://artifacts.apis.io/mindtickle/packages/mindtickle-packages.yml
  title: ''
  type: Packages
  url: packages/mindtickle-packages.yml
- group: design
  href: https://artifacts.apis.io/mindtickle/errors/mindtickle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mindtickle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mindtickle/data-model/mindtickle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mindtickle-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MindTickle
- group: commercial
  href: https://artifacts.apis.io/mindtickle/terms/mindtickle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mindtickle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mindtickle/privacy/mindtickle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mindtickle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mindtickle/compliance/mindtickle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mindtickle-compliance.yml
- group: other
  href: https://artifacts.apis.io/mindtickle/eligibility/mindtickle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mindtickle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mindtickle/ai-preferences/mindtickle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mindtickle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mindtickle/data-license/mindtickle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mindtickle-data-license.yml
coverage:
  detail: No OpenAPI, GraphQL schema, or other machine-readable contract found on the API host despite probing known endpoints.
  evidence:
  - status: 400
    url: https://api.mindtickle.com/openapi.json
  - status: 400
    url: https://api.mindtickle.com/openapi.yaml
  - status: 400
    url: https://api.mindtickle.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Mindtickle is an AI-powered revenue productivity platform that unifies sales enablement, training, coaching, conversation intelligence, and digital sales rooms into a single solution. It provides REST and GraphQL APIs for managing readiness programs, user provisioning, content, call intelligence, and analytics for revenue teams.
finops:
- has_sources: true
  method: derived
  name: Mindtickle Finops
  primary_unit: ''
  service_category: ''
  slug: mindtickle-finops
  template: true
graphqls:
- description: Mindtickle provides a public GraphQL API for its Call AI platform, offering programmatic access to call recordings, transcriptions, coaching scores, and conversation intelligence data. The REST API co
  name: Mindtickle GraphQL API
  slug: mindtickle-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindtickle.png
json_schemas:
- name: GetApiAssethubV2AssetsAsyncExecutionidResponse
  property_count: 7
  slug: mindtickle-get-api-assethub-v2-assets-async-executionid-response
- name: GetServicesDataV10ContentUploadUrlResponse
  property_count: 2
  slug: mindtickle-get-services-data-v10-content-upload-url-response
- name: PostApiAssethubV2AssetsAsyncRequest
  property_count: 18
  slug: mindtickle-post-api-assethub-v2-assets-async-request
- name: PostApiAssethubV2HubHubidUsersManageRequest
  property_count: 5
  slug: mindtickle-post-api-assethub-v2-hub-hubid-users-manage-request
- name: PostApiAssethubV2HubHubidUsersManageResponse
  property_count: 5
  slug: mindtickle-post-api-assethub-v2-hub-hubid-users-manage-response
- name: PostApiAssethubV2HubRequest
  property_count: 4
  slug: mindtickle-post-api-assethub-v2-hub-request
- name: PostPublicGraphapiRequest
  property_count: 2
  slug: mindtickle-post-public-graphapi-request
- name: PostPublicGraphapiResponse
  property_count: 2
  slug: mindtickle-post-public-graphapi-response
- name: PutReportsReportidAnnualPdfResponse
  property_count: 2
  slug: mindtickle-put-reports-reportid-annual-pdf-response
jsonld:
- class_count: 13
  name: Mindtickle Context
  property_count: 25
  slug: mindtickle-context
layout: provider
modified: '2026-08-14'
name: Mindtickle
nav: Providers
network: true
overview: 'Mindtickle is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Assethub API, Public API, Reports API, and 3 more. Tagged areas include Sales Enablement, Revenue Productivity, Sales Readiness, Coaching, and Conversation Intelligence.


  The Mindtickle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mindtickle''s developer surface includes getting-started guide, pricing, documentation, engineering blog, product news, status page, support, and 41 more developer resources.'
plans:
- name: Mindtickle Plans Pricing
  plan_count: 0
  slug: mindtickle-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Mindtickle Rate Limits
  slug: mindtickle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Mindtickle API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: mindtickle-rules
scopes:
- name: Mindtickle Scopes
  scope_count: 7
  slug: mindtickle-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.07
      facet: regulatory
      mean: 18.4
      score: 52.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.8
  coverage:
    artifact_dirs: 42
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 38.1
    developer_ergonomics: 51.2
    discoverability: 80.4
    operational_transparency: 59.5
  previous_composite: 57.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mindtickle/mindtickle-2026-06-20T185602.png
security:
- kind: authentication
  name: Mindtickle Authentication
  slug: mindtickle-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Mindtickle Domain Security
  slug: mindtickle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mindtickle Vulnerability Disclosure
  slug: mindtickle-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Mindtickle Trust Center
  slug: mindtickle-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR
slug: mindtickle
tags:
- Sales Enablement
- Revenue Productivity
- Sales Readiness
- Coaching
- Conversation Intelligence
- LMS
- Content Management
- Call AI
- Revenue Intelligence
website: https://www.mindtickle.com/
---
