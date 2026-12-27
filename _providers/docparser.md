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
    agent_skills: false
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
    event_surface_described: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Docparser Agentic Access
  operation_count: 8
  slug: docparser-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.docparser.com/v1
  baseurl_source: declared
  description: Upload and manage documents for parsing
  name: Docparser Documents API
  slug: docparser-documents-api
- baseURL: https://api.docparser.com/v1
  baseurl_source: declared
  description: Manage document parser configurations
  name: Docparser Parsers API
  slug: docparser-parsers-api
- baseURL: https://api.docparser.com/v1
  baseurl_source: declared
  description: Health check and connectivity test
  name: Docparser Ping API
  slug: docparser-ping-api
- baseURL: https://api.docparser.com/v1
  baseurl_source: declared
  description: Retrieve parsed data results
  name: Docparser Results API
  slug: docparser-results-api
artifact_total: 28
collections:
- collection_type: postman
  name: Docparser REST Documents API
  slug: postman-docparser-documents-api
- collection_type: postman
  name: Docparser REST Documents Parsers API
  slug: postman-docparser-parsers-api
- collection_type: postman
  name: Docparser REST Documents Ping API
  slug: postman-docparser-ping-api
- collection_type: postman
  name: Docparser REST Documents Results API
  slug: postman-docparser-results-api
- collection_type: open
  name: Docparser REST Documents API
  slug: open-docparser-documents-api
- collection_type: open
  name: Docparser REST Documents Parsers API
  slug: open-docparser-parsers-api
- collection_type: open
  name: Docparser REST Documents Ping API
  slug: open-docparser-ping-api
- collection_type: open
  name: Docparser REST Documents Results API
  slug: open-docparser-results-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/docparser/overview
- group: agent
  href: https://artifacts.apis.io/docparser/agentic-access/docparser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docparser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docparser/security/docparser-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docparser-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docparser/security/docparser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docparser-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docparser/authentication/docparser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docparser-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://docparser.com
- group: docs
  title: ''
  type: Documentation
  url: https://docparser.com/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Docparser
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docparser
- group: other
  title: ''
  type: X
  url: https://x.com/docparser
- group: company
  title: ''
  type: Blog
  url: https://docparser.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://docparser.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.docparser.com/
- group: design
  title: ''
  type: Webhooks
  url: https://docparser.com/integrations/webhooks/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Docparser
- group: commercial
  href: https://artifacts.apis.io/docparser/plans/docparser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docparser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docparser/rate-limits/docparser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docparser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docparser/finops/docparser-finops.yml
  title: ''
  type: FinOps
  url: finops/docparser-finops.yml
- group: other
  href: https://artifacts.apis.io/docparser/compliance/docparser-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docparser-compliance.yml
created: '2026-06-13'
description: Docparser is a document data extraction REST API that enables developers and businesses to parse structured data from PDFs, Word documents, and scanned image files using custom parsing rules. The platform supports advanced zonal OCR, pattern recognition, and anchor keyword detection for automating data extraction from invoices, contracts, purchase orders, bank statements, HR forms, and shipping documents. Docparser provides a REST API with endpoints for uploading documents, fetching parsed results, managing parsers, and re-processing documents, along with webhook support for real-time data delivery and official SDKs for PHP, Node.js, and Salesforce Apex.
examples:
- key_count: 19
  name: Get Results By Document Response
  slug: get-results-by-document-response
- key_count: 1
  name: Ping Response
  slug: ping-response
- key_count: 3
  name: Upload Document Base64 Request
  slug: upload-document-base64-request
- key_count: 4
  name: Upload Document Response
  slug: upload-document-response
finops:
- has_sources: false
  method: generated
  name: Docparser Finops
  primary_unit: ''
  service_category: ''
  slug: docparser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docparser.png
json_schemas:
- name: Docparser Document Upload Response
  property_count: 4
  slug: docparser-document-upload
- name: Docparser Parsed Result
  property_count: 7
  slug: docparser-parsed-result
- name: Docparser Parser
  property_count: 2
  slug: docparser-parser
jsonld:
- class_count: 5
  name: Docparser Context
  property_count: 25
  slug: docparser-context
layout: provider
modified: '2026-06-13'
name: Docparser
nav: Providers
network: true
overview: 'Docparser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Documents API, Parsers API, Ping API, and 1 more. Tagged areas include Document Parsing, Data Extraction, PDF, OCR, and Document Automation.


  The Docparser catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Docparser''s developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Docparser Plans Pricing
  plan_count: 4
  slug: docparser-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 8
  name: Docparser Rate Limits
  slug: docparser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Docparser — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: docparser-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 57.5
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docparser/docparser-2026-06-20T180109.png
security:
- kind: authentication
  name: Docparser Authentication
  slug: docparser-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Docparser Domain Security
  slug: docparser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Docparser Trust Center
  slug: docparser-trust-center
  summary_line: GDPR
slug: docparser
tags:
- Document Parsing
- Data Extraction
- PDF
- OCR
- Document Automation
- Invoices
- Contracts
- REST API
website: https://docparser.com
---
