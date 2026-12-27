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
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Inkit Agentic Access
  operation_count: 15
  slug: inkit-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.inkit.com/v1
  baseurl_source: declared
  description: Batch document render operations
  name: Inkit Batches API
  slug: inkit-batches-api
- baseURL: https://api.inkit.com/v1
  baseurl_source: declared
  description: Manage stored documents
  name: Inkit Documents API
  slug: inkit-documents-api
- baseURL: https://api.inkit.com/v1
  baseurl_source: declared
  description: Manage document folders
  name: Inkit Folders API
  slug: inkit-folders-api
- baseURL: https://api.inkit.com/v1
  baseurl_source: declared
  description: Generate and retrieve document renders (PDFs)
  name: Inkit Renders API
  slug: inkit-renders-api
- baseURL: https://api.inkit.com/v1
  baseurl_source: declared
  description: Manage document templates
  name: Inkit Templates API
  slug: inkit-templates-api
artifact_total: 30
collections:
- collection_type: postman
  name: Inkit Document Generation Batches API
  slug: postman-inkit-batches-api
- collection_type: postman
  name: Inkit Document Generation Batches Documents API
  slug: postman-inkit-documents-api
- collection_type: postman
  name: Inkit Document Generation Batches Folders API
  slug: postman-inkit-folders-api
- collection_type: postman
  name: Inkit Document Generation Batches Renders API
  slug: postman-inkit-renders-api
- collection_type: postman
  name: Inkit Document Generation Batches Templates API
  slug: postman-inkit-templates-api
- collection_type: open
  name: Inkit Document Generation Batches API
  slug: open-inkit-batches-api
- collection_type: open
  name: Inkit Document Generation Batches Documents API
  slug: open-inkit-documents-api
- collection_type: open
  name: Inkit Document Generation Batches Folders API
  slug: open-inkit-folders-api
- collection_type: open
  name: Inkit Document Generation Batches Renders API
  slug: open-inkit-renders-api
- collection_type: open
  name: Inkit Document Generation Batches Templates API
  slug: open-inkit-templates-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/inkit/overview
- group: agent
  href: https://artifacts.apis.io/inkit/agentic-access/inkit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inkit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inkit/security/inkit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inkit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inkit/security/inkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inkit/authentication/inkit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inkit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.inkit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inkit.com/docs/welcome-to-inkit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inkit
- group: design
  href: https://artifacts.apis.io/inkit/vocabulary/inkit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inkit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inkit/json-ld/inkit-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/inkit-context.jsonld
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inkit
- group: other
  title: ''
  type: X
  url: https://x.com/inkittweet
- group: company
  title: ''
  type: Blog
  url: https://www.inkit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inkit.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inkit.com/
- group: commercial
  href: https://artifacts.apis.io/inkit/plans/inkit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inkit/rate-limits/inkit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inkit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inkit/finops/inkit-finops.yml
  title: ''
  type: FinOps
  url: finops/inkit-finops.yml
created: '2026-06-12'
description: Inkit is a Secure Document Generation (SDG) platform that enables organizations to generate, sign, store, and distribute documents in total privacy. The platform provides a REST API for rendering HTML templates into PDFs, automating document workflows, and managing digital signatures at scale. Inkit supports enterprise-grade security and compliance including HIPAA, SOC 2, FedRAMP, and IL4/IL5 certifications, making it suitable for regulated industries such as financial services, utilities, and government. The API allows developers to generate documents from templates, invoke workflow automation, manage mail piece delivery, and integrate document operations into their own applications using SDKs available for Python, Node.js, Go, and Java.
examples:
- key_count: 2
  name: Inkit Create Batch Request
  slug: inkit-create-batch-request
- key_count: 3
  name: Inkit Create Render Request
  slug: inkit-create-render-request
- key_count: 7
  name: Inkit Create Render Response
  slug: inkit-create-render-response
finops:
- has_sources: false
  method: generated
  name: Inkit Finops
  primary_unit: ''
  service_category: ''
  slug: inkit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inkit.png
json_schemas:
- name: Inkit Document
  property_count: 7
  slug: inkit-document
- name: Inkit Render
  property_count: 7
  slug: inkit-render
- name: Inkit Template
  property_count: 8
  slug: inkit-template
jsonld:
- class_count: 8
  name: Inkit Context
  property_count: 17
  slug: inkit-context
layout: provider
modified: '2026-06-12'
name: Inkit
nav: Providers
network: true
overview: 'Inkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batches API, Documents API, Folders API, and 2 more. Tagged areas include Document Generation, PDF, Templates, Digital Signature, and Workflows.


  The Inkit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inkit''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Inkit Plans Pricing
  plan_count: 4
  slug: inkit-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Inkit Rate Limits
  slug: inkit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Inkit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: inkit-jsonschema-spectral-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.08
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 70.7
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 39.1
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inkit/inkit-2026-06-20T183355.png
security:
- kind: authentication
  name: Inkit Authentication
  slug: inkit-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inkit Domain Security
  slug: inkit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Inkit Trust Center
  slug: inkit-trust-center
  summary_line: SOC 2, HIPAA
slug: inkit
tags:
- Document Generation
- PDF
- Templates
- Digital Signature
- Workflows
- Document Management
- Secure Documents
- Compliance
- HIPAA
- Enterprise
website: https://www.inkit.com
---
