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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: paginated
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Zoho Creator Agentic Access
  operation_count: 27
  slug: zoho-creator-agentic-access
  summary_line: 27 operations · 10 acting
api_count: 1
apis:
- baseURL: https://www.zohoapis.com
  baseurl_source: declared
  description: APIs to insert a large set of data into a form
  name: Zoho Creator Bulk Insert APIs API
  slug: zoho-creator-bulk-insert-apis-api
- baseURL: https://www.zohoapis.com
  baseurl_source: declared
  description: APIs to fetch a large set of data in a report
  name: Zoho Creator Bulk Read APIs API
  slug: zoho-creator-bulk-read-apis-api
- baseURL: https://www.zohoapis.com
  baseurl_source: declared
  description: APIs to add, update, delete or get records in a form/report
  name: Zoho Creator Data APIs API
  slug: zoho-creator-data-apis-api
- baseURL: https://www.zohoapis.com
  baseurl_source: declared
  description: APIs to upload or download files in a report
  name: Zoho Creator File APIs API
  slug: zoho-creator-file-apis-api
- baseURL: https://www.zohoapis.com
  baseurl_source: declared
  description: Get list of applications, forms, reports and fields
  name: Zoho Creator Meta APIs API
  slug: zoho-creator-meta-apis-api
- baseURL: https://www.zohoapis.com
  baseurl_source: declared
  description: APIs to add or get records in a published form/report
  name: Zoho Creator Publish APIs API
  slug: zoho-creator-publish-apis-api
artifact_total: 35
collections:
- collection_type: open
  name: Zoho Creator API v2 conforming OpenAPI Specification Bulk Insert APIs API
  slug: open-zoho-creator-bulk-insert-apis-api
- collection_type: open
  name: Zoho Creator API v2 conforming OpenAPI Specification Bulk Insert APIs Bulk Read APIs API
  slug: open-zoho-creator-bulk-read-apis-api
- collection_type: open
  name: Zoho Creator API v2 conforming OpenAPI Specification Bulk Insert APIs Data APIs API
  slug: open-zoho-creator-data-apis-api
- collection_type: open
  name: Zoho Creator API v2 conforming OpenAPI Specification Bulk Insert APIs File APIs API
  slug: open-zoho-creator-file-apis-api
- collection_type: open
  name: Zoho Creator API v2 conforming OpenAPI Specification Bulk Insert APIs Meta APIs API
  slug: open-zoho-creator-meta-apis-api
- collection_type: open
  name: Zoho Creator API v2 conforming OpenAPI Specification Bulk Insert APIs Publish APIs API
  slug: open-zoho-creator-publish-apis-api
common:
- group: design
  href: https://artifacts.apis.io/zoho-creator/rules/zoho-creator-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-creator-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-creator/rules/zoho-creator-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-creator-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-creator/json-ld/zoho-creator-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-creator-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-creator/vocabulary/zoho-creator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-creator-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoho-creator/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-creator/conventions/zoho-creator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-creator-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-creator/errors/zoho-creator-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-creator-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-creator/errors/zoho-creator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-creator-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-creator/conformance/zoho-creator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-creator-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-creator/llms/zoho-creator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-creator-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-creator/well-known/zoho-creator-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-creator-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-creator/well-known/zoho-creator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-creator-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-creator/hosts/zoho-creator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-creator-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-creator/integrations/zoho-creator-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-creator-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-creator/vendors/zoho-creator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-creator-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: agent
  href: https://artifacts.apis.io/zoho-creator/agentic-access/zoho-creator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-creator-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-creator/security/zoho-creator-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-creator-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-creator/security/zoho-creator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-creator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-creator/authentication/zoho-creator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-creator-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-creator/scopes/zoho-creator-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-creator-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/creator/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/creator/help/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zohocreator/
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/creator
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/creator/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://zohostatus.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ZohoCreator
- group: docs
  title: ''
  type: APIReference
  url: https://www.zoho.com/creator/help/api/v2.1/
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/creator/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/creator/signup.html
- group: commercial
  href: https://artifacts.apis.io/zoho-creator/plans/zoho-creator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-creator-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-creator/rate-limits/zoho-creator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-creator-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-creator/finops/zoho-creator-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-creator-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zoho/ZohoCreator-ClaudeCode-plugin
created: '2026-06-13'
description: Zoho Creator is a low-code application development platform with a REST API for managing forms, records, reports, workflows, and custom application data. The API enables developers to perform CRUD operations on application data, upload and download files, retrieve metadata about forms and reports, execute custom server-side functions, and build custom API endpoints. It uses OAuth 2.0 for authentication and supports Data APIs, Publish APIs, File APIs, Meta APIs, Bulk Read APIs, and Custom APIs with an OpenAPI 3.0 specification available for download.
examples:
- key_count: 1
  name: Add Record Request
  slug: add-record-request
- key_count: 3
  name: Add Record Response
  slug: add-record-response
- key_count: 2
  name: Bulk Insert Request
  slug: bulk-insert-request
- key_count: 3
  name: Bulk Job Status Response
  slug: bulk-job-status-response
- key_count: 3
  name: Get Form Fields Response
  slug: get-form-fields-response
- key_count: 3
  name: Get Records Response
  slug: get-records-response
finops:
- has_sources: false
  method: generated
  name: Zoho Creator Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-creator-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-creator.png
json_schemas:
- name: Zoho Creator API Response
  property_count: 3
  slug: zoho-creator-api-response
- name: Zoho Creator Bulk Job
  property_count: 5
  slug: zoho-creator-bulk-job
- name: Zoho Creator Record
  property_count: 5
  slug: zoho-creator-record
jsonld:
- class_count: 0
  name: Zoho Creator Context
  property_count: 25
  slug: zoho-creator-context
layout: provider
modified: '2026-06-13'
name: Zoho Creator
nav: Providers
network: true
overview: 'Zoho Creator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bulk Insert APIs API, Bulk Read APIs API, Data APIs API, and 3 more. Tagged areas include Low-Code, Application Development, No-Code, Forms, and Records.


  The Zoho Creator catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zoho Creator''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, API reference, support, and 33 more developer resources.'
plans:
- name: Zoho Creator Plans Pricing
  plan_count: 4
  slug: zoho-creator-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 12
  name: Zoho Creator Rate Limits
  slug: zoho-creator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zoho Creator — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zoho-creator-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Zoho Creator API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 2
  slug: zoho-creator-rules
scopes:
- name: Zoho Creator Scopes
  scope_count: 10
  slug: zoho-creator-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: strong
  composite: 62.8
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
    base: 59.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/zoho-creator/zoho-creator-2026-06-20T201937.png
security:
- kind: authentication
  name: Zoho Creator Authentication
  slug: zoho-creator-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Creator Domain Security
  slug: zoho-creator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Creator Vulnerability Disclosure
  slug: zoho-creator-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: add-and-update-records
  slug: zoho-creator-add-and-update-records
  url: https://artifacts.apis.io/zoho-creator/skills/zoho-creator-add-and-update-records.md
- name: bulk-export
  slug: zoho-creator-bulk-export
  url: https://artifacts.apis.io/zoho-creator/skills/zoho-creator-bulk-export.md
- name: query-records
  slug: zoho-creator-query-records
  url: https://artifacts.apis.io/zoho-creator/skills/zoho-creator-query-records.md
slug: zoho-creator
tags:
- Low-Code
- Application Development
- No-Code
- Forms
- Records
- Workflows
- Database
- CRUD
- Business Applications
website: https://www.zoho.com/creator/
---
