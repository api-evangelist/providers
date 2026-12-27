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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: pdfbroker-io Agentic Access
  operation_count: 16
  slug: pdfbroker-io-agentic-access
  summary_line: 16 operations · 14 acting
api_count: 1
apis:
- description: PdfBroker.io provides PDF generation services via a REST API.
  name: PdfBroker.io API
  slug: pdfbroker-io-api
- baseURL: https://api.pdfbroker.io
  baseurl_source: declared
  description: The Pdf API from pdfbroker-io — 16 operation(s) for pdf.
  name: pdfbroker-io PDF API
  phrasing_intents:
  - id: getApiPdf
    intent: Ping the PDF API
    question: Is the PDF API up and running?
  - id: getApiV1Pdf
    intent: Ping the v1 PDF API
    question: Is the v1 PDF API responding?
  - id: postApiPdfXslfo
    intent: Render a PDF from an XSL-FO document
    question: How do I turn an XSL-FO document into a PDF?
  - id: postApiV1PdfXslfo
    intent: Render a v1 PDF from an XSL-FO document
    question: Can I render an XSL-FO document into a PDF with the v1 API?
  - id: postApiPdfXslfowithtransform
    intent: Render a PDF from XML transformed with FO
    question: How do I generate a PDF by applying an XSL-FO transform to XML?
  - id: postApiV1PdfXslfowithtransform
    intent: Render an XML document to PDF with an XSL-FO transform
    question: How do I convert an XML data file into a PDF using an XSL-FO transform?
  - id: postApiPdfPdftoimage
    intent: Render a PDF page as an image
    question: How do I turn a PDF page into a bitmap image?
  - id: postApiV1PdfPdftoimage
    intent: Generate an image of a PDF page
    question: How do I turn a PDF page into a raster image?
  phrasing_ops: 16
  slug: pdfbroker-io-pdf-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/pdfbroker-io/agentic-access/pdfbroker-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdfbroker-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pdfbroker-io/plans/pdfbroker-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfbroker-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdfbroker-io/rules/pdfbroker-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfbroker-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfbroker-io/json-ld/pdfbroker-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfbroker-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfbroker-io/vocabulary/pdfbroker-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfbroker-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pdfbroker-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pdfbroker-io/data-model/pdfbroker-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfbroker-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pdfbroker-io/authentication/pdfbroker-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdfbroker-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pdfbroker-io/errors/pdfbroker-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfbroker-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdfbroker-io/conformance/pdfbroker-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfbroker-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdfbroker-io/llms/pdfbroker-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfbroker-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pdfbroker-io/hosts/pdfbroker-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfbroker-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pdfbroker-io/scopes/pdfbroker-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pdfbroker-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pdfbroker-io/security/pdfbroker-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfbroker-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfbroker.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pdfbroker.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pdfbroker.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.pdfbroker.io/docs/openapi-swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pdfbroker.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.pdfbroker.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pdfbroker.io/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pdfbroker.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pdfbroker.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pdfbroker.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.pdfbroker.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.pdfbroker.io/login
- group: commercial
  href: https://artifacts.apis.io/pdfbroker-io/terms/pdfbroker-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pdfbroker-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pdfbroker-io/privacy/pdfbroker-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pdfbroker-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pdfbroker-io/eligibility/pdfbroker-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pdfbroker-io-eligibility.yml
created: '2026-10-30'
description: PdfBroker.io provides a cloud-based PDF generation REST API that converts HTML, CSS, and XSL-FO into PDF/A and PDF/UA compliant documents. It supports OAuth2/OIDC authentication, EU-hosted data residency, and offers multiple service tiers including free, premium, and enterprise plans. The platform includes AI integration, .NET client libraries, and extensive documentation for developers.
finops:
- has_sources: true
  method: derived
  name: pdfbroker-io Finops
  primary_unit: ''
  service_category: ''
  slug: pdfbroker-io-finops
  template: true
image: https://www.pdfbroker.io/assets/images/og-default.png
jsonld:
- class_count: 18
  name: Pdfbroker Io Context
  property_count: 48
  slug: pdfbroker-io-context
layout: provider
modified: '2026-10-30'
name: pdfbroker-io
nav: Providers
network: true
overview: 'pdfbroker-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including PDF API, and 1 more. Tagged areas include PDF Generation, REST API, HTML to PDF, PDF/A, and PDF/UA.


  The pdfbroker-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pdfbroker-io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: pdfbroker-io Plans Pricing
  plan_count: 4
  slug: pdfbroker-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: pdfbroker-io API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: pdfbroker-io-rules
scopes:
- name: pdfbroker-io Scopes
  scope_count: 1
  slug: pdfbroker-io-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.2
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.53
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 54.8
    developer_ergonomics: 62.1
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdfbroker-io/pdfbroker-io-2026-11-03T141033.png
security:
- kind: authentication
  name: pdfbroker-io Authentication
  slug: pdfbroker-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pdfbroker-io Domain Security
  slug: pdfbroker-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: pdfbroker-io-getting-started
  url: https://artifacts.apis.io/pdfbroker-io/skills/pdfbroker-io-getting-started.md
slug: pdfbroker-io
tags:
- PDF Generation
- REST API
- HTML to PDF
- PDF/A
- PDF/UA
- PDF Utilities
- XSL-FO
website: https://pdfbroker.io/
---
