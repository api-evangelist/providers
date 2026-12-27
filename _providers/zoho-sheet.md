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
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: Zoho Sheet Agentic Access
  operation_count: 1
  slug: zoho-sheet-agentic-access
  summary_line: 1 operation · 1 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sheet.zoho.com/api/v2
  baseurl_source: declared
  description: Operations on Zoho Sheet workbooks (spreadsheet files)
  name: Zoho Sheet Workbook API
  slug: zoho-sheet-workbook-api
artifact_total: 26
collections:
- collection_type: open
  name: Zoho Sheet Data Workbook API
  slug: open-zoho-sheet-workbook-api
common:
- group: design
  href: https://artifacts.apis.io/zoho-sheet/conventions/zoho-sheet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-sheet-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho-sheet/rules/zoho-sheet-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-sheet-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-sheet/rules/zoho-sheet-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-sheet-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-sheet/json-ld/zoho-sheet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-sheet-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-sheet/vocabulary/zoho-sheet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-sheet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-sheet/data-model/zoho-sheet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-sheet-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-sheet/errors/zoho-sheet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-sheet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-sheet/conformance/zoho-sheet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-sheet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-sheet/llms/zoho-sheet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-sheet-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-sheet/well-known/zoho-sheet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-sheet-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-sheet/well-known/zoho-sheet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-sheet-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-sheet/hosts/zoho-sheet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zoho-sheet-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-sheet/integrations/zoho-sheet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zoho-sheet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-sheet/vendors/zoho-sheet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zoho-sheet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: agent
  href: https://artifacts.apis.io/zoho-sheet/agentic-access/zoho-sheet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-sheet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sheet/security/zoho-sheet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-sheet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sheet/security/zoho-sheet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-sheet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sheet/authentication/zoho-sheet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-sheet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sheet/scopes/zoho-sheet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-sheet-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/sheet/
- group: docs
  title: ''
  type: Documentation
  url: https://sheet.zoho.com/help/api/v2/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/sheet
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/workplace/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://us.zohostatus.com/
- group: other
  title: ''
  type: X
  url: https://x.com/zoho
- group: commercial
  href: https://artifacts.apis.io/zoho-sheet/plans/zoho-sheet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-sheet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-sheet/rate-limits/zoho-sheet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-sheet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-sheet/finops/zoho-sheet-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-sheet-finops.yml
created: '2026-06-13'
description: Zoho Sheet is an online spreadsheet platform that enables individuals and teams to create, edit, and collaborate on spreadsheets in real time. It offers a RESTful Data API (v2) that allows programmatic access to workbooks, worksheets, cells, formulas, charts, and data import/export. The API supports operations such as creating workbooks, reading and writing tabular data, managing worksheets, handling pivot tables, and applying custom functions. Authentication is handled via OAuth 2.0 with scopes for read‑only and read‑write access, providing secure integration for custom applications and automation workflows.
examples:
- key_count: 4
  name: Add Worksheet
  slug: add-worksheet
- key_count: 4
  name: Oauth Token
  slug: oauth-token
- key_count: 4
  name: Read Worksheet Records
  slug: read-worksheet-records
- key_count: 4
  name: Write Worksheet Records
  slug: write-worksheet-records
finops:
- has_sources: false
  method: generated
  name: Zoho Sheet Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-sheet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-sheet.png
json_schemas:
- name: Zoho Sheet API Response
  property_count: 9
  slug: api-response
- name: Zoho Sheet Cell Record
  property_count: 0
  slug: cell-record
- name: Zoho Sheet Workbook
  property_count: 5
  slug: workbook
- name: ApiResponse
  property_count: 7
  slug: zoho-sheet-api-response
- name: ReadSpreadsheetRequest
  property_count: 7
  slug: zoho-sheet-read-spreadsheet-request
- name: ReadTabularDataRequest
  property_count: 7
  slug: zoho-sheet-read-tabular-data-request
- name: RenameWorksheetRequest
  property_count: 3
  slug: zoho-sheet-rename-worksheet-request
- name: WriteSpreadsheetRequest
  property_count: 4
  slug: zoho-sheet-write-spreadsheet-request
- name: WriteTabularDataRequest
  property_count: 4
  slug: zoho-sheet-write-tabular-data-request
jsonld:
- class_count: 10
  name: Zoho Sheet Context
  property_count: 22
  slug: zoho-sheet-context
layout: provider
modified: '2026-11-25'
name: Zoho Sheet
nav: Providers
network: true
overview: 'Zoho Sheet publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Workbook API. Tagged areas include Spreadsheets, Productivity, Collaboration, Data, and Office.


  The Zoho Sheet catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zoho Sheet''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Zoho Sheet Plans Pricing
  plan_count: 4
  slug: zoho-sheet-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 127
  name: Zoho Sheet Rate Limits
  slug: zoho-sheet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zoho Sheet — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zoho-sheet-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Zoho Sheet API Rules
  rule_count: 76
  severity_counts:
    error: 74
    hint: 0
    info: 1
    warn: 1
  slug: zoho-sheet-rules
scopes:
- name: Zoho Sheet Scopes
  scope_count: 2
  slug: zoho-sheet-scopes
  summary_line: 2 scopes · authorizationCode/implicit/clientCredentials
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.47
  coverage:
    artifact_dirs: 31
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 71.5
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-sheet/zoho-sheet-2026-06-20T201949.png
security:
- kind: authentication
  name: Zoho Sheet Authentication
  slug: zoho-sheet-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Sheet Domain Security
  slug: zoho-sheet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Sheet Vulnerability Disclosure
  slug: zoho-sheet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoho-sheet
tags:
- Spreadsheets
- Productivity
- Collaboration
- Data
- Office
- Zoho
website: https://www.zoho.com/sheet/
---
