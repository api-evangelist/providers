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
    delegated_identity: documented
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
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Smartsheet Agentic Access
  operation_count: 10
  slug: smartsheet-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: 'REST API v2.0 for managing sheets, rows, columns, cells, reports, workspaces, folders, users, groups, attachments, discussions, automation rules, and webhooks. Authentication uses OAuth 2.0 or Bearer '
  name: Smartsheet REST API
  slug: rest-api
- baseURL: https://api.smartsheet.com/2.0
  baseurl_source: declared
  description: Manage columns within sheets.
  name: Smartsheet Columns API
  phrasing_intents:
  - id: listColumns
    intent: List a sheet's columns
    question: What columns are in a sheet?
  phrasing_ops: 1
  slug: smartsheet-columns-api
- baseURL: https://api.smartsheet.com/2.0
  baseurl_source: declared
  description: Retrieve report data.
  name: Smartsheet Reports API
  phrasing_intents:
  - id: listReports
    intent: List my reports
    question: Which reports do I have access to in Smartsheet?
  phrasing_ops: 1
  slug: smartsheet-reports-api
- baseURL: https://api.smartsheet.com/2.0
  baseurl_source: declared
  description: Manage rows within sheets.
  name: Smartsheet Rows API
  phrasing_intents:
  - id: addRows
    intent: Insert rows into a sheet
    question: How do I add new rows to a sheet?
  - id: updateRows
    intent: Update rows in a sheet
    question: How do I change values in existing rows of a sheet?
  phrasing_ops: 2
  slug: smartsheet-rows-api
- baseURL: https://api.smartsheet.com/2.0
  baseurl_source: declared
  description: Manage Smartsheet sheets.
  name: Smartsheet Sheets API
  phrasing_intents:
  - id: listSheets
    intent: List sheets
    question: Which sheets do I have access to?
  - id: createSheet
    intent: Create a sheet
    question: How do I create a new blank sheet?
  - id: getSheet
    intent: Get a sheet
    question: How do I open a sheet with its rows and columns?
  - id: deleteSheet
    intent: Delete a sheet
    question: How do I delete a sheet I no longer need?
  phrasing_ops: 4
  slug: smartsheet-sheets-api
- baseURL: https://api.smartsheet.com/2.0
  baseurl_source: declared
  description: Manage webhook subscriptions.
  name: Smartsheet Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: createWebhook
    intent: Subscribe to a webhook
    question: How do I get notified when a row is updated?
  phrasing_ops: 2
  slug: smartsheet-webhooks-api
artifact_total: 19
collections:
- collection_type: open
  name: Smartsheet Columns API
  slug: open-smartsheet-columns-api
- collection_type: open
  name: Smartsheet Columns Reports API
  slug: open-smartsheet-reports-api
- collection_type: open
  name: Smartsheet Columns Rows API
  slug: open-smartsheet-rows-api
- collection_type: open
  name: Smartsheet Columns Sheets API
  slug: open-smartsheet-sheets-api
- collection_type: open
  name: Smartsheet Columns Webhooks API
  slug: open-smartsheet-webhooks-api
- collection_type: open
  name: Smartsheet API
  slug: open-smartsheet
common:
- group: other
  href: https://artifacts.apis.io/smartsheet/capabilities/smartsheet-capability-edges.yml
  title: Smartsheet Business Capability Map
  type: CapabilityMap
  url: capabilities/smartsheet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartsheet/agentic-access/smartsheet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartsheet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartsheet/security/smartsheet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartsheet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartsheet/security/smartsheet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smartsheet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smartsheet/security/smartsheet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartsheet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartsheet/authentication/smartsheet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartsheet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smartsheet/scopes/smartsheet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smartsheet-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartsheet-com
- group: company
  title: ''
  type: Website
  url: https://www.smartsheet.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.smartsheet.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smartsheet.com/
- group: start
  title: ''
  type: Signup
  url: https://www.smartsheet.com/try-it
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartsheet.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartsheet-platform
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.smartsheet.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.smartsheet.com/blog
- group: other
  href: https://artifacts.apis.io/smartsheet/compliance/smartsheet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartsheet-compliance.yml
created: '2026-05-11'
description: Smartsheet is a SaaS work management and collaboration platform that combines spreadsheet-style sheets, project plans, Gantt charts, dashboards, forms, and workflow automation for teams and enterprises. The Smartsheet REST API provides programmatic access to sheets, rows, columns, reports, workspaces, users, attachments, and webhooks using OAuth 2.0 or API access tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartsheet.png
layout: provider
modified: '2026-05-11'
name: Smartsheet
nav: Providers
network: true
overview: 'Smartsheet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Columns API, Reports API, Rows API, and 3 more. Tagged areas include Work Management, Project Management, Collaboration, Productivity, and Workflow Automation.


  The Smartsheet catalog on APIs.io includes 1 Spectral governance ruleset.


  Smartsheet''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, and 12 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Smartsheet API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: smartsheet-rules
scopes:
- name: Smartsheet Scopes
  scope_count: 10
  slug: smartsheet-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.95
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartsheet/smartsheet-2026-06-20T194052.png
security:
- kind: authentication
  name: Smartsheet Authentication
  slug: smartsheet-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Smartsheet Domain Security
  slug: smartsheet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Smartsheet Vulnerability Disclosure
  slug: smartsheet-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Smartsheet Trust Center
  slug: smartsheet-trust-center
  summary_line: HIPAA, FedRAMP
slug: smartsheet
tags:
- Work Management
- Project Management
- Collaboration
- Productivity
- Workflow Automation
- Spreadsheets
website: https://www.smartsheet.com
---
