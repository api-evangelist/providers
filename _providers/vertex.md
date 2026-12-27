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
    agentic_access: derived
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Vertex Agentic Access
  operation_count: 23
  slug: vertex-agentic-access
  summary_line: 23 operations · 10 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Documents API from Vertex — 1 operation(s) for documents.
  name: Vertex Documents API
  phrasing_intents:
  - id: get_documents_url
    intent: Get a document by URL
    question: How do I fetch a document when I only have its URL?
  phrasing_ops: 1
  slug: vertex-documents-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Problems API from Vertex — 1 operation(s) for problems.
  name: Vertex Problems API
  phrasing_intents:
  - id: get_problems_problemid
    intent: Get a problem
    question: How do I look up a single problem by its ID?
  phrasing_ops: 1
  slug: vertex-problems-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Project API from Vertex — 2 operation(s) for project.
  name: Vertex Project API
  phrasing_intents:
  - id: get_project_solutionreporting_v1_0_docs_using_the_solution_reporting_api
    intent: Read the solution reporting API guide
    question: Where do I find the solution reporting API documentation?
  - id: get_project_vat_compliance_v1_0_docs_upload_customer_data_files
    intent: Read the VAT compliance data upload guide
    question: Where do I upload customer data files for VAT compliance?
  phrasing_ops: 2
  slug: vertex-project-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Reports API from Vertex — 8 operation(s) for reports.
  name: Vertex Reports API
  phrasing_intents:
  - id: delete_api_v1_reports_results_reportresultid
    intent: Hard-delete a report result
    question: How do I permanently delete a report result and its artifact?
  - id: get_api_v1_reports_results_reportresultid
    intent: Get a report result by ID
    question: How do I fetch the full metadata of one report result?
  - id: post_api_v1_reports_results_reportresultid_cancel
    intent: Cancel a pending or processing report result
    question: How do I cancel a report result that is still pending or processing?
  - id: get_api_v1_reports_definitionid_results_reportresultid
    intent: Get a report result by definition and ID
    question: How do I fetch a report result when I know both its definition and result ID?
  - id: delete_api_v1_reports_reportid
    intent: Archive a report definition
    question: How do I archive a report definition instead of deleting it?
  - id: get_api_v1_reports_reportid
    intent: Get a report definition
    question: How do I fetch the full metadata of a saved report definition?
  - id: put_api_v1_reports_reportid
    intent: Update a saved report definition
    question: How do I change the schedule or settings of a saved report?
  - id: post_api_v1_reports_reportid_results
    intent: Run a report definition and create a result
    question: How do I execute a saved report and create a new report result?
  phrasing_ops: 11
  slug: vertex-reports-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Schedules API from Vertex — 1 operation(s) for schedules.
  name: Vertex Schedules API
  phrasing_intents:
  - id: delete_api_v1_schedules_scheduleid
    intent: Delete or disable a schedule
    question: How do I permanently disable a schedule?
  - id: get_api_v1_schedules_scheduleid
    intent: Get a schedule's full metadata
    question: What details are stored on a single schedule?
  - id: put_api_v1_schedules_scheduleid
    intent: Update an existing schedule
    question: How do I change an existing schedule?
  phrasing_ops: 3
  slug: vertex-schedules-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Templates API from Vertex — 1 operation(s) for templates.
  name: Vertex Templates API
  phrasing_intents:
  - id: get_api_v1_templates_templateid
    intent: Get one template definition
    question: What does a single template definition contain?
  phrasing_ops: 1
  slug: vertex-templates-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Vertex API API from Vertex — 2 operation(s) for vertex api.
  name: Vertex Vertex API
  phrasing_intents:
  - id: get
    intent: Get the report definitions root
    question: What report definitions are available?
  - id: get_api_v1_v1id
    intent: Retrieve a report definition
    question: How do I look up one saved report definition by its ID?
  - id: post_api_v1_v1id
    intent: Create a saved report definition from a template
    question: How do I save a new report definition based on an existing template?
  phrasing_ops: 3
  slug: vertex-vertex-api-api
- baseURL: https://dash.readme.com
  baseurl_source: declared
  description: The Vertex Ws API from Vertex — 1 operation(s) for vertex ws.
  name: Vertex Vertex Ws API
  phrasing_intents:
  - id: get_vertex_ws_v2_supplies
    intent: List WS supplies
    question: What WS supplies are available?
  phrasing_ops: 1
  slug: vertex-vertex-ws-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/vertex/agentic-access/vertex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vertex/well-known/vertex-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertex-status-security.txt
- group: design
  href: https://artifacts.apis.io/vertex/rules/vertex-rules.yml
  title: ''
  type: Spectral
  url: rules/vertex-rules.yml
- group: design
  href: https://artifacts.apis.io/vertex/json-ld/vertex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertex-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertex/vocabulary/vertex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vertex/data-model/vertex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertex-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vertexinc.com/
- group: design
  href: https://artifacts.apis.io/vertex/conformance/vertex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vertex/llms/vertex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertex-llms.txt
- group: agent
  href: https://artifacts.apis.io/vertex/well-known/vertex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertex-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertex/hosts/vertex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertex-hosts.yml
- group: other
  href: https://artifacts.apis.io/vertex/vendors/vertex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vertex-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vertexinc.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.vertexinc.com/company/news/latest-news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vertexinc
- group: auth
  href: https://artifacts.apis.io/vertex/security/vertex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vertex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vertex/security/vertex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vertexinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vertexinc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vertexinc.com/
- group: operate
  title: ''
  type: Support
  url: https://www.vertexinc.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vertexinc.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vertexinc.com/vertex-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/vertex/terms/vertex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vertex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vertex/privacy/vertex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vertex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vertex/compliance/vertex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vertex-compliance.yml
- group: other
  href: https://artifacts.apis.io/vertex/eligibility/vertex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vertex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vertex/data-license/vertex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vertex-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Developer portal pages are rendered via JavaScript and do not expose a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.vertexinc.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Vertex Inc. provides tax technology software and solutions that help businesses automate global tax compliance, calculate taxes, and manage tax data across multiple jurisdictions. Their platform integrates with ERP, e‑commerce, and financial systems, offering APIs for tax calculation, filing, and reporting, enabling enterprises to streamline tax processes and reduce compliance risk.
image: https://www.vertexinc.com/sites/default/files/styles/1_91_1_ratio_for_social_media_sharing/public/2025-05/marketeture-homepage-hero-lg.png?itok=AUYSkhPk
json_schemas:
- name: GetProblemsProblemidResponse
  property_count: 5
  slug: vertex-get-problems-problemid-response
jsonld:
- class_count: 1
  name: Vertex Context
  property_count: 5
  slug: vertex-context
layout: provider
modified: '2026-10-13'
name: Vertex
nav: Providers
network: true
overview: 'Vertex is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Documents API, Problems API, Project API, and 5 more. Tagged areas include Company, Tax, Compliance, and Automation.


  The Vertex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vertex''s developer surface includes documentation, API reference, support, and 25 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Vertex API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: vertex-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 12.8
    discoverability: 82.1
    operational_transparency: 28.6
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vertex/vertex-2026-11-03T145731.png
security:
- kind: domain-security
  name: Vertex Domain Security
  slug: vertex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vertex Trust Center
  slug: vertex-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: vertex
tags:
- Company
- Tax
- Compliance
- Automation
website: https://www.vertexinc.com/
---
