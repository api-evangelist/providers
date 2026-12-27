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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: PDFfiller Agentic Access
  operation_count: 73
  slug: pdffiller-agentic-access
  summary_line: 73 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage OAuth applications
  name: PDFfiller Applications API
  slug: pdffiller-applications-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: OAuth 2.0 authentication token management
  name: PDFfiller Auth API
  slug: pdffiller-auth-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage webhook callbacks for document events
  name: PDFfiller Callbacks API
  slug: pdffiller-callbacks-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage custom branding logos
  name: PDFfiller Custom Logos API
  slug: pdffiller-custom-logos-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage fillable form links and submissions
  name: PDFfiller Fillable Forms API
  slug: pdffiller-fillable-forms-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Organize documents into folders
  name: PDFfiller Folders API
  slug: pdffiller-folders-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage eSignature requests and workflows
  name: PDFfiller Signature Requests API
  slug: pdffiller-signature-requests-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage PDF document templates
  name: PDFfiller Templates API
  slug: pdffiller-templates-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Manage embedded document tokens
  name: PDFfiller Tokens API
  slug: pdffiller-tokens-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Document utility tools (merge, convert)
  name: PDFfiller Tools API
  slug: pdffiller-tools-api
- baseURL: https://api.pdffiller.com/v2/
  baseurl_source: declared
  description: Retrieve current user information
  name: PDFfiller Users API
  slug: pdffiller-users-api
artifact_total: 37
collections:
- collection_type: open
  name: PDFfiller REST Applications API
  slug: open-pdffiller-applications-api
- collection_type: open
  name: PDFfiller REST Applications Auth API
  slug: open-pdffiller-auth-api
- collection_type: open
  name: PDFfiller REST Applications Callbacks API
  slug: open-pdffiller-callbacks-api
- collection_type: open
  name: PDFfiller REST Applications Custom Logos API
  slug: open-pdffiller-custom-logos-api
- collection_type: open
  name: PDFfiller REST Applications Fillable Forms API
  slug: open-pdffiller-fillable-forms-api
- collection_type: open
  name: PDFfiller REST Applications Folders API
  slug: open-pdffiller-folders-api
- collection_type: open
  name: PDFfiller REST Applications Signature Requests API
  slug: open-pdffiller-signature-requests-api
- collection_type: open
  name: PDFfiller REST Applications Templates API
  slug: open-pdffiller-templates-api
- collection_type: open
  name: PDFfiller REST Applications Tokens API
  slug: open-pdffiller-tokens-api
- collection_type: open
  name: PDFfiller REST Applications Tools API
  slug: open-pdffiller-tools-api
- collection_type: open
  name: PDFfiller REST Applications Users API
  slug: open-pdffiller-users-api
common:
- group: other
  href: https://artifacts.apis.io/pdffiller/capabilities/pdffiller-capability-edges.yml
  title: PDFfiller Business Capability Map
  type: CapabilityMap
  url: capabilities/pdffiller-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pdffiller/agentic-access/pdffiller-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdffiller-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pdffiller/security/pdffiller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdffiller-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pdffiller/authentication/pdffiller-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdffiller-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pdffiller/scopes/pdffiller-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pdffiller-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.pdffiller.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pdffiller.com/docs/pdffiller/zmnt034fyekxf-pdf-filler-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pdffiller.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pdffiller
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pdffiller-com
- group: company
  title: ''
  type: Blog
  url: https://blog.pdffiller.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pdffiller.com/en/pdf-api-pricing.htm
- group: other
  title: ''
  type: X
  url: https://x.com/pdf_filler
- group: commercial
  href: https://artifacts.apis.io/pdffiller/plans/pdffiller-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdffiller-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdffiller/rate-limits/pdffiller-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdffiller-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdffiller/finops/pdffiller-finops.yml
  title: ''
  type: FinOps
  url: finops/pdffiller-finops.yml
created: '2026-06-13'
description: PDFfiller is an online PDF editing and e-signature platform that provides a REST API for filling, editing, signing, converting, and managing PDF documents programmatically. The API enables developers to embed PDF editing, form-building, signature request workflows, and document management capabilities into their own applications. It is part of the airSlate family of products and supports OAuth 2.0 authentication with a base URL of https://api.pdffiller.com/v2/.
examples:
- key_count: 4
  name: PDFfiller Create Fillable Form Example
  slug: pdffiller-create-fillable-form-example
- key_count: 4
  name: PDFfiller Create Signature Request Example
  slug: pdffiller-create-signature-request-example
- key_count: 4
  name: PDFfiller Oauth Token Example
  slug: pdffiller-oauth-token-example
finops:
- has_sources: false
  method: generated
  name: PDFfiller Finops
  primary_unit: ''
  service_category: ''
  slug: pdffiller-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pdffiller.png
json_schemas:
- name: FillableForm
  property_count: 22
  slug: pdffiller-fillable-form
- name: SignatureRequest
  property_count: 11
  slug: pdffiller-signature-request
- name: Template
  property_count: 9
  slug: pdffiller-template
jsonld:
- class_count: 63
  name: Pdffiller Context
  property_count: 2
  slug: pdffiller-context
layout: provider
modified: '2026-06-13'
name: PDFfiller
nav: Providers
network: true
overview: 'PDFfiller publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Applications API, Auth API, Callbacks API, and 8 more. Tagged areas include PDF, E-Signature, Document Management, Form Builder, and PDF Editing.


  The PDFfiller catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PDFfiller''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: PDFfiller Plans Pricing
  plan_count: 3
  slug: pdffiller-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: PDFfiller Rate Limits
  slug: pdffiller-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PDFfiller — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pdffiller-jsonschema-spectral-rules
scopes:
- name: PDFfiller Scopes
  scope_count: 2
  slug: pdffiller-scopes
  summary_line: 2 scopes · password/clientCredentials
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 62.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdffiller/pdffiller-2026-06-20T191529.png
security:
- kind: authentication
  name: PDFfiller Authentication
  slug: pdffiller-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PDFfiller Domain Security
  slug: pdffiller-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdffiller
tags:
- PDF
- E-Signature
- Document Management
- Form Builder
- PDF Editing
- Document Workflow
website: https://www.pdffiller.com
---
