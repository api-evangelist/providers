---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 113
  human_in_the_loop: 2
  name: Onna Agentic Access
  operation_count: 220
  slug: onna-agentic-access
  summary_line: 220 operations · 113 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Account Users API from Onna, for account users.
  name: Onna Account Users API
  slug: onna-account-users-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Address Book: Audit Events API from Onna, for address book: audit events.'
  name: 'Onna Address Book: Audit Events API'
  slug: onna-address-book-audit-events-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Address Book: Employee Collections API from Onna, for address book: employee collections.'
  name: 'Onna Address Book: Employee Collections API'
  slug: onna-address-book-employee-collections-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Address Book: Employee Overrides API from Onna, for address book: employee overrides.'
  name: 'Onna Address Book: Employee Overrides API'
  slug: onna-address-book-employee-overrides-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Address Book: Employees API from Onna, for address book: employees.'
  name: 'Onna Address Book: Employees API'
  slug: onna-address-book-employees-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Address Book: Field Conflict Rules API from Onna, for address book: field conflict rules.'
  name: 'Onna Address Book: Field Conflict Rules API'
  slug: onna-address-book-field-conflict-rules-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Address Book: Source Accounts API from Onna, for address book: source accounts.'
  name: 'Onna Address Book: Source Accounts API'
  slug: onna-address-book-source-accounts-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Our API uses OAuth 2's Client Credentials Grant to authenticate your requests. This grant type is especially suited for machine-to-machine (M2M) applications, such as the applications you build on top
  name: Onna Authentication API
  slug: onna-authentication-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: '**Collections** are designed to facilitate the management and collaboration of data within workspaces. Workspaces serve as centralized locations where data from multiple sources can be organized and s'
  name: Onna Collections API
  slug: onna-collections-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Data Imports API from Onna, for data imports.
  name: Onna Data Imports API
  slug: onna-data-imports-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Documents API from Onna, for documents.
  name: Onna Documents API
  slug: onna-documents-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Download the original content of a resource as a byte stream.
  name: Onna Download API
  slug: onna-download-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Exports are a collection of files from either a search or a datasource, based on the settings configured. Exports can include additional metadata, related files, natives, PDFs, or extracted text in do
  name: Onna Exports API
  slug: onna-exports-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Fields API from Onna, for fields.
  name: Onna Fields API
  slug: onna-fields-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Folders are containers for your files or other folders. A place where you can group your resources together, like in any desktop operating system. This collection includes all the endpoints that enabl
  name: Onna Folders API
  slug: onna-folders-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Some operations run asynchronously and answer with a job ID instead of a result. Poll a job with these endpoints to follow it to completion and read its outcome.
  name: Onna Jobs API
  slug: onna-jobs-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Custodians API from Onna, for legal hold: custodians.'
  name: 'Onna Legal Hold: Custodians API'
  slug: onna-legal-hold-custodians-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Logos API from Onna, for legal hold: logos.'
  name: 'Onna Legal Hold: Logos API'
  slug: onna-legal-hold-logos-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Matters API from Onna, for legal hold: matters.'
  name: 'Onna Legal Hold: Matters API'
  slug: onna-legal-hold-matters-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Notification Tasks API from Onna, for legal hold: notification tasks.'
  name: 'Onna Legal Hold: Notification Tasks API'
  slug: onna-legal-hold-notification-tasks-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Notification Templates API from Onna, for legal hold: notification templates.'
  name: 'Onna Legal Hold: Notification Templates API'
  slug: onna-legal-hold-notification-templates-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Notifications API from Onna, for legal hold: notifications.'
  name: 'Onna Legal Hold: Notifications API'
  slug: onna-legal-hold-notifications-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: SMTP Settings API from Onna, for legal hold: smtp settings.'
  name: 'Onna Legal Hold: SMTP Settings API'
  slug: onna-legal-hold-smtp-settings-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Legal Hold: Sources API from Onna, for legal hold: sources.'
  name: 'Onna Legal Hold: Sources API'
  slug: onna-legal-hold-sources-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: A preservation places collected data under legal hold so it cannot be modified or deleted while a matter is open. These endpoints create and finish preservations, list the datasources that can be pres
  name: Onna Preservations API
  slug: onna-preservations-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Productions API from Onna, for productions.
  name: Onna Productions API
  slug: onna-productions-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Project Stages API from Onna, for project stages.
  name: Onna Project Stages API
  slug: onna-project-stages-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Projects API from Onna, for projects.
  name: Onna Projects API
  slug: onna-projects-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Create a file resource, and read, update, or delete any resource by ID — Slack messages, emails, files, tickets, and anything else ingested into Onna. Read our developer documentation to learn more ab
  name: Onna Resources API
  slug: onna-resources-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'You can ingest a wide range of raw files. Here''s the details of what raw files you can view in the UI: - Media (Audio, Video, Images) - PDFs - Microsoft Documents (DOC, DOCX, PPT, PPTX), rendered as P'
  name: 'Onna Resources: Files API'
  slug: onna-resources-files-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: '## Running a search `POST /search` sends the same JSON body the Onna UI posts to `@frontsearch`. ### Request fields | Field | Required | Notes | | --- | --- | --- | | `advanced` | yes | JSON-logic que'
  name: Onna Search API
  slug: onna-search-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: A search term report counts how many documents in a scope match each of a list of search terms. Reports made here appear on the dashboard's Search Term Reports screen, and reports made there can be re
  name: Onna Search Term Reports API
  slug: onna-search-term-reports-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Templates API from Onna, for templates.
  name: Onna Templates API
  slug: onna-templates-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Operations to interact with credentials
  name: 'Onna Transfers: Credentials API'
  slug: onna-transfers-credentials-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Operations to interact with transfers
  name: 'Onna Transfers: Transfers API'
  slug: onna-transfers-transfers-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: A generic endpoint to upload a raw file to an existing resource (ticket, file, etc). Our upload engine is based on the [TUS protocol](https://tus.io/ "TUS protocol website") and treats every upload as
  name: Onna Upload API
  slug: onna-upload-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: API Utils, such as the `health` endpoint.
  name: Onna Utils API
  slug: onna-utils-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: 'The Wallet is a store where external credentials are stored in Onna platform. A WalletEntry is an entity that holds a single credential. It can be either a plain string or a JSON object and can store '
  name: Onna Wallet API
  slug: onna-wallet-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: '[Workspaces](https://help.onna.com/hc/en-us/articles/4628449003292-Creating-and-Managing-Workspaces) are locations where you can collect data coming from different sources, organize it, and collaborat'
  name: Onna Workspaces API
  slug: onna-workspaces-api
- baseURL: https://api.onna.com/logikcull/v1
  baseurl_source: declared
  description: The Accounts API from Onna, for accounts.
  name: Onna Accounts API
  slug: onna-accounts-api
- baseURL: https://api.onna.com/v1
  baseurl_source: declared
  description: Custom fields attach account-defined metadata to workspaces. These endpoints list and create the fields defined for an account. Enabling a field on a workspace and setting its value is done through th
  name: Onna Custom Fields API
  slug: onna-custom-fields-api
artifact_total: 65
common:
- group: agent
  href: https://artifacts.apis.io/onna/agentic-access/onna-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onna-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/onna/rate-limits/onna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onna-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onna/plans/onna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onna-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onna/rules/onna-rules.yml
  title: ''
  type: Spectral
  url: rules/onna-rules.yml
- group: design
  href: https://artifacts.apis.io/onna/json-ld/onna-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onna-context.jsonld
- group: design
  href: https://artifacts.apis.io/onna/vocabulary/onna-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onna-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/onna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onna/data-model/onna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onna-data-model.yml
- group: operate
  href: https://artifacts.apis.io/onna/changelog/onna-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onna-changelog.yml
- group: design
  href: https://artifacts.apis.io/onna/conventions/onna-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onna-conventions.yml
- group: design
  href: https://artifacts.apis.io/onna/conventions/onna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onna-conventions.yml
- group: start
  href: https://artifacts.apis.io/onna/sandbox/onna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/onna-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.onna.com/
- group: operate
  href: https://artifacts.apis.io/onna/lifecycle/onna-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/onna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onna/lifecycle/onna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onna/errors/onna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onna/conformance/onna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onna-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onna/llms/onna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onna-llms.txt
- group: other
  href: https://artifacts.apis.io/onna/hosts/onna-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onna-hosts.yml
- group: build
  href: https://artifacts.apis.io/onna/integrations/onna-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onna-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onna/vendors/onna-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onna-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onna/authentication/onna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onna-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onna/security/onna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onna-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onna/security/onna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onna.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.onna.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.onna.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://dev.onna.com/fundamentals/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.onna.com/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.onna.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.onna.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onna.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.onna.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revealdata.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://dev.onna.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.revealdata.com/onna
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onna
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.revealdata.com/privacy-policy
created: '2026-12-23'
description: Onna is a data collection and management platform for eDiscovery, now part of Reveal Data Corporation. It connects collaboration and SaaS tools such as Slack, Google Workspace, Microsoft 365, Zoom, Atlassian, Box and AI assistants like ChatGPT and Claude into one defensible, searchable platform so legal, compliance, IT, information security and HR teams can preserve, collect, search, cull and export data. The Onna Platform API, documented on the Onna Developer Hub, ingests data from any source and manages workspaces, collections, preservations, legal holds, searches and exports.
image: https://cdn.prod.website-files.com/69c4f2ca2ade66e931805e12/69ea35d9b72462382479c6ec_og-image-onna.webp
json_schemas:
- name: CreateExportRequestBody
  property_count: 20
  slug: onna-create-export-request-body
- name: dat_loadfile
  property_count: 6
  slug: onna-dat-loadfile
- name: data_import
  property_count: 14
  slug: onna-data-import
- name: document
  property_count: 7
  slug: onna-document
- name: EChatGPTCreateCollectionRequestBody
  property_count: 15
  slug: onna-echat-gptcreate-collection-request-body
- name: EslackCreateCollectionRequestBody
  property_count: 15
  slug: onna-eslack-create-collection-request-body
- name: field
  property_count: 6
  slug: onna-field
- name: GenericCreateCollectionRequestBody
  property_count: 15
  slug: onna-generic-create-collection-request-body
- name: GSuiteCreateCollectionRequestBody
  property_count: 15
  slug: onna-gsuite-create-collection-request-body
- name: Office365CreateCollectionRequestBody
  property_count: 15
  slug: onna-office365-create-collection-request-body
- name: project
  property_count: 6
  slug: onna-project
- name: s3_upload
  property_count: 4
  slug: onna-s3-upload
jsonld:
- class_count: 120
  name: Onna Context
  property_count: 214
  slug: onna-context
layout: provider
modified: '2026-12-23'
name: Onna
nav: Providers
network: true
overview: 'Onna publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Account Users API, Address Book: Audit Events API, Address Book: Employee Collections API, and 38 more. Tagged areas include eDiscovery, Data Collection, Legal Tech, Legal Hold, and Compliance.


  The Onna catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Onna''s developer surface includes changelog, sandbox, authentication, API reference, documentation, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: Onna Plans Pricing
  plan_count: 2
  slug: onna-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Onna Rate Limits
  slug: onna-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Onna API Rules
  rule_count: 66
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 18
  slug: onna-rules
scopes:
- name: Onna Scopes
  scope_count: 0
  slug: onna-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.6
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Onna Authentication
  slug: onna-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Onna Domain Security
  slug: onna-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Onna Trust Center
  slug: onna-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 3
skills:
- name: onna-ingest-data
  slug: onna-ingest-data
  url: https://artifacts.apis.io/onna/skills/onna-ingest-data.md
- name: onna-preserve-data
  slug: onna-preserve-data
  url: https://artifacts.apis.io/onna/skills/onna-preserve-data.md
- name: onna-search-and-export
  slug: onna-search-and-export
  url: https://artifacts.apis.io/onna/skills/onna-search-and-export.md
slug: onna
tags:
- eDiscovery
- Data Collection
- Legal Tech
- Legal Hold
- Compliance
- Information Security
- Collaboration Tools
website: https://onna.com/
---
