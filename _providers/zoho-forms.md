---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Zoho Forms Agentic Access
  operation_count: 11
  slug: zoho-forms-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 4
apis:
- baseURL: https://www.zohoapis.com/forms/v1
  baseurl_source: declared
  description: Lists the forms in a Zoho Forms account and returns a form's details, including its fields and their API names, over the Zoho Forms REST API v1 with OAuth 2.0.
  name: Zoho Forms Forms API
  slug: zoho-forms-api
- baseURL: https://www.zohoapis.com/forms/v1
  baseurl_source: declared
  description: Adds, lists, retrieves and searches form records (entries) in Zoho Forms through the REST API v1, with OAuth 2.0 scopes per resource.
  name: Zoho Forms Records API
  slug: zoho-forms-records-api
- baseURL: https://www.zohoapis.com/forms/v1
  baseurl_source: declared
  description: Lists a form's reports and lists or searches the records shown in a report in Zoho Forms through the REST API v1.
  name: Zoho Forms Reports API
  slug: zoho-forms-reports-api
- baseURL: https://upload.zoho.com/v3/files/formsapi-v1
  baseurl_source: declared
  description: Uploads file attachments for use in Upload fields and downloads file attachments from Zoho Forms records, served from Zoho's upload host.
  name: Zoho Forms Files API
  slug: zoho-forms-files-api
artifact_total: 28
asyncapis:
- description: ''
  name: Zoho Forms Webhooks
  slug: zoho-forms-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: agent
  href: https://artifacts.apis.io/zoho-forms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/asyncapi/zoho-forms-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zoho-forms-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/conventions/zoho-forms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-forms-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/lifecycle/zoho-forms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-forms-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/zoho-forms/agentic-access/zoho-forms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-forms-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/rules/zoho-forms-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-forms-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/json-ld/zoho-forms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-forms-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-forms/vocabulary/zoho-forms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-forms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/data-model/zoho-forms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-forms-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-forms/errors/zoho-forms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-forms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-forms/conformance/zoho-forms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-forms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-forms/llms/zoho-forms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-forms-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-forms/well-known/zoho-forms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-forms-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-forms/well-known/zoho-forms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-forms-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-forms/hosts/zoho-forms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-forms-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-forms/integrations/zoho-forms-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-forms-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-forms/vendors/zoho-forms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-forms-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zoho-forms/scopes/zoho-forms-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-forms-scopes.yml
- group: auth
  href: https://artifacts.apis.io/zoho-forms/authentication/zoho-forms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-forms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-forms/security/zoho-forms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-forms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-forms/security/zoho-forms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-forms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/forms/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/forms/help/restapi/v1/introduction/
- group: docs
  title: ''
  type: APIReference
  url: https://www.zoho.com/forms/help/restapi/v1/introduction/
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/kb/forms
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/forms/signup.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zoho-forms
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/forms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/forms/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://us.zohostatus.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ZohoForms
- group: commercial
  href: https://artifacts.apis.io/zoho-forms/plans/zoho-forms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-forms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-forms/rate-limits/zoho-forms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-forms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-forms/finops/zoho-forms-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-forms-finops.yml
created: '2026-06-13'
description: Online form builder with a REST API for managing forms, entries, reports, and integrating form data with other Zoho and third-party applications. Supports drag-and-drop form creation, conditional logic, workflow automation, payment collection, and offline mobile data capture with 150+ app integrations.
finops:
- has_sources: false
  method: generated
  name: Zoho Forms Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-forms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-forms.png
json_schemas:
- name: FileUploadResponse
  property_count: 4
  slug: zoho-forms-file-upload-response
- name: FormListSuccessResponse
  property_count: 4
  slug: zoho-forms-form-list-success-response
- name: FormMetadataSuccessResponse
  property_count: 4
  slug: zoho-forms-form-metadata-success-response
- name: RecordListSuccessResponse
  property_count: 4
  slug: zoho-forms-record-list-success-response
- name: RecordSubmitRequest
  property_count: 1
  slug: zoho-forms-record-submit-request
- name: RecordSubmitSuccessResponse
  property_count: 4
  slug: zoho-forms-record-submit-success-response
- name: RecordSuccessResponse
  property_count: 4
  slug: zoho-forms-record-success-response
- name: ReportListSuccessResponse
  property_count: 4
  slug: zoho-forms-report-list-success-response
- name: ReportRecordsListSuccessResponse
  property_count: 4
  slug: zoho-forms-report-records-list-success-response
- name: ReportRecordsSearchRequest
  property_count: 5
  slug: zoho-forms-report-records-search-request
- name: ReportRecordsSearchSuccessResponse
  property_count: 4
  slug: zoho-forms-report-records-search-success-response
jsonld:
- class_count: 34
  name: Zoho Forms Context
  property_count: 64
  slug: zoho-forms-context
layout: provider
modified: '2026-11-25'
name: Zoho Forms
nav: Providers
network: true
overview: 'Zoho Forms publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Forms API, Records API, Reports API, and 1 more. Tagged areas include Forms, Form Builder, Surveys, Data Collection, and Workflow Automation.


  The Zoho Forms catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zoho Forms'' developer surface includes getting-started guide, authentication, documentation, API reference, support, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: Zoho Forms Plans Pricing
  plan_count: 5
  slug: zoho-forms-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 6
  name: Zoho Forms Rate Limits
  slug: zoho-forms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Zoho Forms API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: zoho-forms-rules
scopes:
- name: Zoho Forms Scopes
  scope_count: 10
  slug: zoho-forms-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.07
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 57.6
    discoverability: 89.3
    operational_transparency: 69.0
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-forms/zoho-forms-2026-06-20T201939.png
security:
- kind: authentication
  name: Zoho Forms Authentication
  slug: zoho-forms-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Forms Domain Security
  slug: zoho-forms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Forms Vulnerability Disclosure
  slug: zoho-forms-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: zoho-forms-export-records
  slug: zoho-forms-export-records
  url: https://artifacts.apis.io/zoho-forms/skills/zoho-forms-export-records.md
- name: zoho-forms-submit-record
  slug: zoho-forms-submit-record
  url: https://artifacts.apis.io/zoho-forms/skills/zoho-forms-submit-record.md
slug: zoho-forms
tags:
- Forms
- Form Builder
- Surveys
- Data Collection
- Workflow Automation
- No-Code
- Zoho
website: https://www.zoho.com/forms/
---
