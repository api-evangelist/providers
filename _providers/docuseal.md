---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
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
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: DocuSeal Agentic Access
  operation_count: 22
  slug: docuseal-agentic-access
  summary_line: 22 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.docuseal.com
  baseurl_source: declared
  description: Signature requests can be initiated with Submissions API. Submissions can contain one submitter if signed by a single party or multiple submitters if the document template form contains signatures and
  name: DocuSeal Submissions API
  phrasing_intents:
  - id: getSubmissions
    intent: List document signature submissions
    question: Which signature requests have been sent out for a given template?
  - id: createSubmission
    intent: Send a signature request from a template
    question: How do I send a signature request to several submitters from a template?
  - id: getSubmission
    intent: Get a signature request
    question: What are the details of one signature request?
  - id: archiveSubmission
    intent: Archive a signature request
    question: How do I archive a signature request I no longer need?
  - id: getSubmissionDocuments
    intent: Download a signature request's documents
    question: Where do I get the partially filled documents of a signature request?
  - id: createSubmissionsFromEmails
    intent: Send signature requests to email addresses
    question: How do I send a signature request to a list of email addresses without a template?
  - id: createSubmissionFromPdf
    intent: Create a signature request from a PDF
    question: How do I make a PDF fillable and send it for signature?
  - id: createSubmissionFromDocx
    intent: Create a signature request from a DOCX
    question: How do I send a Word document for signature with dynamic content variables?
  phrasing_ops: 9
  slug: docuseal-submissions-api
- baseURL: https://api.docuseal.com
  baseurl_source: declared
  description: Submitters API allows you to load all details provided by the signer of the document.
  name: DocuSeal Submitters API
  phrasing_intents:
  - id: getSubmitter
    intent: Get a submitter and their documents
    question: How do I see the documents and field values a specific submitter has filled in?
  - id: updateSubmitter
    intent: Update a submitter's details or re-send emails
    question: How do I change a submitter's name or phone number?
  - id: getSubmitters
    intent: List submitters
    question: Which submitters have completed a submission?
  phrasing_ops: 3
  slug: docuseal-submitters-api
- baseURL: https://api.docuseal.com
  baseurl_source: declared
  description: Templates represent reusable document signing forms with fields and signatures to be collected. It's possible to create unique template forms with fields and signatures using HTML or with tagged PDFs.
  name: DocuSeal Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List document templates
    question: Which document templates are available to me?
  - id: getTemplate
    intent: Get a document template
    question: What are the details of one document template?
  - id: archiveTemplate
    intent: Archive a document template
    question: How do I archive a document template?
  - id: updateTemplate
    intent: Rename or move a template
    question: Can I rename a document template or move it to another folder?
  - id: addDocumentToTemplate
    intent: Add, remove or replace documents in a template
    question: Can I add a new PDF or DOCX file to an existing template?
  - id: cloneTemplate
    intent: Clone a document template
    question: Can I make a copy of an existing document template?
  - id: createTemplateFromHtml
    intent: Create a template from HTML
    question: Can I generate a fillable PDF template from HTML?
  - id: createTemplateFromDocx
    intent: Create a template from a Word DOCX document
    question: How do I turn a Word document into a fillable DocuSeal template?
  phrasing_ops: 10
  slug: docuseal-templates-api
artifact_total: 25
collections:
- collection_type: postman
  name: DocuSeal Submissions API
  slug: postman-docuseal-submissions-api
- collection_type: postman
  name: DocuSeal Submissions Submitters API
  slug: postman-docuseal-submitters-api
- collection_type: postman
  name: DocuSeal Submissions Templates API
  slug: postman-docuseal-templates-api
- collection_type: open
  name: DocuSeal Submissions API
  slug: open-docuseal-submissions-api
- collection_type: open
  name: DocuSeal Submissions Submitters API
  slug: open-docuseal-submitters-api
- collection_type: open
  name: DocuSeal Submissions Templates API
  slug: open-docuseal-templates-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/docuseal/overview
- group: agent
  href: https://artifacts.apis.io/docuseal/agentic-access/docuseal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docuseal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docuseal/security/docuseal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docuseal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docuseal/security/docuseal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docuseal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docuseal/security/docuseal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docuseal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docuseal/authentication/docuseal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docuseal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.docuseal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.docuseal.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.docuseal.com/resources/quick-start
- group: docs
  title: ''
  type: Guides
  url: https://www.docuseal.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.docuseal.com/docs/api
- group: other
  title: ''
  type: Developers
  url: https://www.docuseal.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docusealco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docuseal
- group: company
  title: ''
  type: Blog
  url: https://www.docuseal.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.docuseal.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docuseal.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.docuseal.net/
- group: design
  title: ''
  type: Webhooks
  url: https://www.docuseal.com/resources/use-webhooks
- group: other
  title: ''
  type: OnPremises
  url: https://www.docuseal.com/on-premises
- group: other
  title: ''
  type: SigningAPI
  url: https://www.docuseal.com/signing-api
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/docuseal/docuseal/documentation/baauu23/docuseal-api
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/plans/docuseal-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/rate-limits/docuseal-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/finops/docuseal-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/vocabulary/docuseal-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/json-ld/docuseal-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/json-schema/docuseal-submission-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/json-schema/docuseal-template-schema.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/examples/docuseal-create-submission-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/docuseal/refs/heads/main/examples/docuseal-create-template-from-pdf-example.json
- group: other
  href: https://artifacts.apis.io/docuseal/compliance/docuseal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docuseal-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docusealco/docuseal-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docusealco/docuseal-cli
created: 2026-06-12
description: DocuSeal is an open-source document signing platform that provides a REST API for building electronic signature workflows into applications. The API supports creating and managing templates, sending signature requests via submissions, and tracking signing status through submitter endpoints. DocuSeal supports embedding signing forms directly into web applications using JavaScript SDKs for React, Vue, and Angular. Webhooks deliver real-time events when documents are viewed, started, or completed by signers. The platform is available as a cloud-hosted service with US and EU data residency options, or as a self-hosted on-premises deployment under an AGPL-3.0 open-source license.
examples:
- key_count: 4
  name: DocuSeal Create Submission Example
  slug: docuseal-create-submission-example
- key_count: 4
  name: DocuSeal Create Template From Pdf Example
  slug: docuseal-create-template-from-pdf-example
finops:
- has_sources: true
  method: derived
  name: DocuSeal Finops
  primary_unit: user
  service_category: ''
  slug: docuseal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docuseal.png
json_schemas:
- name: DocuSeal Submission
  property_count: 18
  slug: docuseal-submission
- name: DocuSeal Template
  property_count: 18
  slug: docuseal-template
jsonld:
- class_count: 0
  name: Docuseal Context
  property_count: 61
  slug: docuseal-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.docuseal.com over HTTP; 2 tools listed.
  name: DocuSeal MCP Server
  slug: docuseal
modified: '2026-06-12'
name: DocuSeal
nav: Providers
network: true
overview: 'DocuSeal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Submissions API, Submitters API, and Templates API. Tagged areas include E-Signature, Document Management, PDF, Templates, and Open Source.


  The DocuSeal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DocuSeal''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, changelog, pricing, and 27 more developer resources.'
plans:
- name: DocuSeal Plans Pricing
  plan_count: 8
  slug: docuseal-plans-pricing
- name: DocuSeal Price Estimates
  plan_count: 0
  slug: docuseal-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: DocuSeal Rate Limits
  slug: docuseal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: DocuSeal — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: docuseal-jsonschema-spectral-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.4
  coverage:
    artifact_dirs: 29
    catalog_earned: 63.3
    catalog_earned_first_party: 12.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 9.8
    contract_quality: 55.2
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docuseal/docuseal-2026-06-20T180122.png
security:
- kind: authentication
  name: DocuSeal Authentication
  slug: docuseal-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DocuSeal Domain Security
  slug: docuseal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DocuSeal Vulnerability Disclosure
  slug: docuseal-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: DocuSeal Trust Center
  slug: docuseal-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: docuseal
tags:
- E-Signature
- Document Management
- PDF
- Templates
- Open Source
- Webhook
- Embeddings
website: https://www.docuseal.com/
---
