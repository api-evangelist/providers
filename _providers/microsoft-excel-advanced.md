---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Microsoft Excel (Advanced) Agentic Access
  operation_count: 22
  slug: microsoft-excel-advanced-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- description: TypeScript-based automation API for Excel on the web and desktop.
  name: Office Scripts API
  slug: office-scripts-api
- description: JavaScript API for building Excel add-ins and extensions.
  name: Excel JavaScript API
  slug: excel-javascript-api
- description: API for creating custom functions in Excel using JavaScript.
  name: Excel Custom Functions API
  slug: excel-custom-functions-api
- description: REST API for accessing Excel files stored in OneDrive and SharePoint.
  name: Excel REST API (OneDrive)
  slug: excel-rest-api-onedrive
- description: Pre-built connector for automating Excel workflows in Power Automate.
  name: Power Automate Excel Connector
  slug: power-automate-excel-connector
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Chart operations
  name: Microsoft Excel (Advanced) Charts API
  slug: microsoft-excel-advanced-charts-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Workbook function calls
  name: Microsoft Excel (Advanced) Functions API
  slug: microsoft-excel-advanced-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Range cell operations
  name: Microsoft Excel (Advanced) Range API
  slug: microsoft-excel-advanced-range-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Workbook session management
  name: Microsoft Excel (Advanced) Sessions API
  slug: microsoft-excel-advanced-sessions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Excel table operations
  name: Microsoft Excel (Advanced) Tables API
  slug: microsoft-excel-advanced-tables-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Worksheet operations
  name: Microsoft Excel (Advanced) Worksheets API
  slug: microsoft-excel-advanced-worksheets-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Named item operations
  name: Microsoft Excel (Advanced) Named Items API
  slug: microsoft-excel-advanced-named-items-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations on table columns
  name: Microsoft Excel (Advanced) Table Columns API
  slug: microsoft-excel-advanced-table-columns-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations on table rows
  name: Microsoft Excel (Advanced) Table Rows API
  slug: microsoft-excel-advanced-table-rows-api
artifact_total: 40
collections:
- collection_type: open
  name: Microsoft Graph Excel Charts API
  slug: open-microsoft-excel-advanced-charts-api
- collection_type: open
  name: Microsoft Graph Excel Charts Functions API
  slug: open-microsoft-excel-advanced-functions-api
- collection_type: open
  name: Microsoft Graph Excel Charts NamedItems API
  slug: open-microsoft-excel-advanced-nameditems-api
- collection_type: open
  name: Microsoft Graph Excel Charts Range API
  slug: open-microsoft-excel-advanced-range-api
- collection_type: open
  name: Microsoft Graph Excel Charts Sessions API
  slug: open-microsoft-excel-advanced-sessions-api
- collection_type: open
  name: Microsoft Graph Excel Charts TableColumns API
  slug: open-microsoft-excel-advanced-tablecolumns-api
- collection_type: open
  name: Microsoft Graph Excel Charts TableRows API
  slug: open-microsoft-excel-advanced-tablerows-api
- collection_type: open
  name: Microsoft Graph Excel Charts Tables API
  slug: open-microsoft-excel-advanced-tables-api
- collection_type: open
  name: Microsoft Graph Excel Charts Worksheets API
  slug: open-microsoft-excel-advanced-worksheets-api
- collection_type: open
  name: Microsoft Graph Excel API
  slug: open-microsoft-excel-advanced
common:
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/rules/microsoft-excel-advanced-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-excel-advanced-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/json-ld/microsoft-excel-advanced-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-excel-advanced-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/vocabulary/microsoft-excel-advanced-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-excel-advanced-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-excel-advanced/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/data-model/microsoft-excel-advanced-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-excel-advanced-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-excel-advanced/changelog/microsoft-excel-advanced-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-excel-advanced-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/conventions/microsoft-excel-advanced-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-excel-advanced-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/lifecycle/microsoft-excel-advanced-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-excel-advanced-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/errors/microsoft-excel-advanced-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-excel-advanced-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-excel-advanced/conformance/microsoft-excel-advanced-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-excel-advanced-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-excel-advanced/llms/microsoft-excel-advanced-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-excel-advanced-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-excel-advanced/well-known/microsoft-excel-advanced-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-excel-advanced-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-excel-advanced/well-known/microsoft-excel-advanced-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-excel-advanced-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-excel-advanced/hosts/microsoft-excel-advanced-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-excel-advanced-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-excel-advanced/vendors/microsoft-excel-advanced-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-excel-advanced-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-excel-advanced/packages/microsoft-excel-advanced-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-excel-advanced-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azurenetworkingblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: auth
  href: https://artifacts.apis.io/microsoft-excel-advanced/security/microsoft-excel-advanced-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-excel-advanced-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-excel-advanced/plans/microsoft-excel-advanced-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-excel-advanced-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-excel-advanced/rate-limits/microsoft-excel-advanced-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-excel-advanced-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-excel-advanced/finops/microsoft-excel-advanced-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-excel-advanced-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-excel-advanced/agentic-access/microsoft-excel-advanced-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-excel-advanced-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-excel-advanced/security/microsoft-excel-advanced-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-excel-advanced-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-excel-advanced/security/microsoft-excel-advanced-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-excel-advanced-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-excel-advanced/authentication/microsoft-excel-advanced-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-excel-advanced-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-excel-advanced/scopes/microsoft-excel-advanced-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-excel-advanced-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/microsoft-365
- group: docs
  title: ''
  type: Authentication Guide
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.microsoft/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/
- group: commercial
  href: https://artifacts.apis.io/microsoft-excel-advanced/terms/microsoft-excel-advanced-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-excel-advanced-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-excel-advanced/deprecation/microsoft-excel-advanced-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-excel-advanced-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-excel-advanced/compliance/microsoft-excel-advanced-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-excel-advanced-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-excel-advanced/eligibility/microsoft-excel-advanced-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-excel-advanced-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-excel-advanced/ai-preferences/microsoft-excel-advanced-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-excel-advanced-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-excel-advanced/data-license/microsoft-excel-advanced-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-excel-advanced-data-license.yml
created: '2024-01-01'
description: Advanced automation and integration APIs for Microsoft Excel, enabling programmatic access to spreadsheet data, formulas, charts, and automation capabilities through Microsoft Graph, Office Scripts, JavaScript add-ins, custom functions, OneDrive REST endpoints, and Power Automate connectors.
finops:
- has_sources: true
  method: derived
  name: Microsoft Excel (Advanced) Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-excel-advanced-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-excel-advanced.png
json_schemas:
- name: Range
  property_count: 12
  slug: microsoft-excel-advanced-range
- name: WorksheetCollection
  property_count: 1
  slug: microsoft-excel-advanced-worksheet-collection
- name: Worksheet
  property_count: 4
  slug: microsoft-excel-advanced-worksheet
jsonld:
- class_count: 3
  name: Microsoft Excel Advanced Context
  property_count: 17
  slug: microsoft-excel-advanced-context
layout: provider
modified: '2026-04-28'
name: Microsoft Excel (Advanced)
nav: Providers
network: true
overview: 'Microsoft Excel (Advanced) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Charts API, Functions API, Range API, and 11 more. Tagged areas include Automation, Business Intelligence, Data Analysis, Office, and Spreadsheets.


  The Microsoft Excel (Advanced) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Excel (Advanced)''s developer surface includes changelog, support, engineering blog, getting-started guide, documentation, authentication, developer portal, and 41 more developer resources.'
plans:
- name: Microsoft Excel (Advanced) Plans Pricing
  plan_count: 0
  slug: microsoft-excel-advanced-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Microsoft Excel (Advanced) Rate Limits
  slug: microsoft-excel-advanced-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Microsoft Excel (Advanced) API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-excel-advanced-rules
scopes:
- name: Microsoft Excel (Advanced) Scopes
  scope_count: 4
  slug: microsoft-excel-advanced-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.65
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 66.7
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-excel-advanced/microsoft-excel-advanced-2026-06-20T185500.png
security:
- kind: authentication
  name: Microsoft Excel (Advanced) Authentication
  slug: microsoft-excel-advanced-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Excel (Advanced) Domain Security
  slug: microsoft-excel-advanced-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Excel (Advanced) Vulnerability Disclosure
  slug: microsoft-excel-advanced-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Excel (Advanced) Trust Center
  slug: microsoft-excel-advanced-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: append-table-rows
  slug: microsoft-excel-advanced-append-table-rows
  url: https://artifacts.apis.io/microsoft-excel-advanced/skills/microsoft-excel-advanced-append-table-rows.md
- name: update-range
  slug: microsoft-excel-advanced-update-range
  url: https://artifacts.apis.io/microsoft-excel-advanced/skills/microsoft-excel-advanced-update-range.md
slug: microsoft-excel-advanced
tags:
- Automation
- Business Intelligence
- Data Analysis
- Office
- Spreadsheets
website: https://www.microsoft.com/
---
