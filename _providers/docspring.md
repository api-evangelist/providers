---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: DocSpring Agentic Access
  operation_count: 35
  slug: docspring-agentic-access
  summary_line: 35 operations · 22 acting
api_count: 1
apis:
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Authentication API from DocSpring — 1 operation(s) for authentication.
  name: DocSpring Authentication API
  slug: docspring-authentication-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Combine PDFs API from DocSpring — 2 operation(s) for combine pdfs.
  name: DocSpring Combine PDFs API
  slug: docspring-combine-pdfs-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Custom Files API from DocSpring — 2 operation(s) for custom files.
  name: DocSpring Custom Files API
  slug: docspring-custom-files-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Data Requests API from DocSpring — 3 operation(s) for data requests.
  name: DocSpring Data Requests API
  slug: docspring-data-requests-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Folders API from DocSpring — 4 operation(s) for folders.
  name: DocSpring Folders API
  slug: docspring-folders-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The PDF Submissions API from DocSpring — 4 operation(s) for pdf submissions.
  name: DocSpring PDF Submissions API
  slug: docspring-pdf-submissions-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Submission Batches API from DocSpring — 2 operation(s) for submission batches.
  name: DocSpring Submission Batches API
  slug: docspring-submission-batches-api
- baseURL: https://sync.api.docspring.com/api/v1
  baseurl_source: declared
  description: The Templates API from DocSpring — 8 operation(s) for templates.
  name: DocSpring Templates API
  slug: docspring-templates-api
artifact_total: 58
collections:
- collection_type: open
  name: DocSpring Authentication API
  slug: open-docspring-authentication-api
- collection_type: open
  name: DocSpring Authentication Combine PDFs API
  slug: open-docspring-combine-pdfs-api
- collection_type: open
  name: DocSpring Authentication Custom Files API
  slug: open-docspring-custom-files-api
- collection_type: open
  name: DocSpring Authentication Data Requests API
  slug: open-docspring-data-requests-api
- collection_type: open
  name: DocSpring Authentication Folders API
  slug: open-docspring-folders-api
- collection_type: open
  name: DocSpring Authentication PDF Submissions API
  slug: open-docspring-pdf-submissions-api
- collection_type: open
  name: DocSpring Authentication Submission Batches API
  slug: open-docspring-submission-batches-api
- collection_type: open
  name: DocSpring Authentication Templates API
  slug: open-docspring-templates-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/docspring/overview
- group: agent
  href: https://artifacts.apis.io/docspring/agentic-access/docspring-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docspring-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docspring/security/docspring-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docspring-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docspring/security/docspring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docspring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docspring/security/docspring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docspring-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docspring/authentication/docspring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docspring-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://docspring.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docspring.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/DocSpring
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docspring
- group: company
  title: ''
  type: Blog
  url: https://docspring.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://docspring.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.docspring.com/
- group: other
  title: ''
  type: X
  url: https://x.com/DocSpring
- group: commercial
  href: https://artifacts.apis.io/docspring/plans/docspring-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docspring-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docspring/rate-limits/docspring-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docspring-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docspring/finops/docspring-finops.yml
  title: ''
  type: FinOps
  url: finops/docspring-finops.yml
- group: other
  href: https://artifacts.apis.io/docspring/compliance/docspring-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docspring-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docspring/docspring-agent-playbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docspring/standardsupport
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docspring/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docspring/cigen
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docspring/visualci
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docspring/db-cutover
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docspring.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: DocSpring is a PDF generation platform with a REST API for filling PDF templates with dynamic data, generating documents programmatically, and managing template libraries. It supports synchronous and asynchronous PDF generation, batch submissions, combined PDF merging, data request workflows, e-signatures, and HTML-to-PDF conversion.
examples:
- key_count: 4
  name: Create Combined Submission
  slug: create-combined-submission
- key_count: 3
  name: Create Data Request
  slug: create-data-request
- key_count: 4
  name: Create Folder
  slug: create-folder
- key_count: 4
  name: Create Submission
  slug: create-submission
- key_count: 3
  name: List Templates
  slug: list-templates
- key_count: 3
  name: Test Authentication
  slug: test-authentication
finops:
- has_sources: false
  method: generated
  name: DocSpring Finops
  primary_unit: ''
  service_category: ''
  slug: docspring-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docspring.png
json_schemas:
- name: combined_submission
  property_count: 14
  slug: combined_submission
- name: combined_submission_action
  property_count: 7
  slug: combined_submission_action
- name: custom_file
  property_count: 2
  slug: custom_file
- name: error_or_multiple_errors_response
  property_count: 3
  slug: error_or_multiple_errors_response
- name: error_response
  property_count: 2
  slug: error_response
- name: folder
  property_count: 4
  slug: folder
- name: json_schema
  property_count: 9
  slug: json_schema
- name: multiple_errors_response
  property_count: 2
  slug: multiple_errors_response
- name: submission
  property_count: 27
  slug: submission
- name: submission_422_response
  property_count: 4
  slug: submission_422_response
- name: submission_action
  property_count: 7
  slug: submission_action
- name: submission_batch
  property_count: 8
  slug: submission_batch
- name: submission_preview
  property_count: 9
  slug: submission_batch_with_submissions
- name: submission_data_request
  property_count: 21
  slug: submission_data_request
- name: submission_data_request_event
  property_count: 7
  slug: submission_data_request_event
- name: submission_data_request_show
  property_count: 22
  slug: submission_data_request_show
- name: submission_data_request_token
  property_count: 4
  slug: submission_data_request_token
- name: submission_preview
  property_count: 24
  slug: submission_preview
- name: success_error_response
  property_count: 2
  slug: success_error_response
- name: success_multiple_errors_response
  property_count: 2
  slug: success_multiple_errors_response
- name: template
  property_count: 53
  slug: template
- name: template_add_fields_response
  property_count: 3
  slug: template_add_fields_response
- name: template_delete_response
  property_count: 4
  slug: template_delete_response
- name: template_preview
  property_count: 42
  slug: template_preview
- name: template_publish_version_response
  property_count: 3
  slug: template_publish_version_response
- name: upload_presign_response
  property_count: 4
  slug: upload_presign_response
jsonld:
- class_count: 11
  name: Docspring Context
  property_count: 55
  slug: docspring-context
layout: provider
modified: '2026-06-13'
name: DocSpring
nav: Providers
network: true
overview: 'DocSpring publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Combine PDFs API, Custom Files API, and 5 more. Tagged areas include PDF, Document Generation, PDF Templates, E-Signature, and Forms.


  The DocSpring catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DocSpring''s developer surface includes authentication, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: DocSpring Plans Pricing
  plan_count: 4
  slug: docspring-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: DocSpring Rate Limits
  slug: docspring-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DocSpring — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: docspring-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 68.7
    developer_ergonomics: 30.7
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docspring/docspring-2026-06-20T180114.png
security:
- kind: authentication
  name: DocSpring Authentication
  slug: docspring-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DocSpring Domain Security
  slug: docspring-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DocSpring Vulnerability Disclosure
  slug: docspring-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DocSpring Trust Center
  slug: docspring-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: docspring
tags:
- PDF
- Document Generation
- PDF Templates
- E-Signature
- Forms
- HTML to PDF
- Document Automation
website: https://docspring.com/
---
