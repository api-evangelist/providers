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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: PDFShift Agentic Access
  operation_count: 15
  slug: pdfshift-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The account API from PDFShift — 1 operation(s) for account.
  name: PDFShift Account API
  slug: pdfshift-account-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The Convert API from PDFShift — 4 operation(s) for convert.
  name: PDFShift Convert API
  slug: pdfshift-convert-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The credits API from PDFShift — 1 operation(s) for credits.
  name: PDFShift Credits API
  slug: pdfshift-credits-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The details API from PDFShift — 1 operation(s) for details.
  name: PDFShift Details API
  slug: pdfshift-details-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The Invoices API from PDFShift — 1 operation(s) for invoices.
  name: PDFShift Invoices API
  slug: pdfshift-invoices-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The Logs API from PDFShift — 2 operation(s) for logs.
  name: PDFShift Logs API
  slug: pdfshift-logs-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The templates API from PDFShift — 4 operation(s) for templates.
  name: PDFShift Templates API
  slug: pdfshift-templates-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The usage API from PDFShift — 1 operation(s) for usage.
  name: PDFShift Usage API
  slug: pdfshift-usage-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The api-keys API from PDFShift, for api-keys.
  name: PDFShift API Keys API
  slug: pdfshift-api-keys-api
- baseURL: https://api.pdfshift.io/v3
  baseurl_source: declared
  description: The pricing API from PDFShift, for pricing.
  name: PDFShift Pricing API
  slug: pdfshift-pricing-api
artifact_total: 57
collections:
- collection_type: open
  name: PDFShift API Documentation account API
  slug: open-pdfshift-account-api
- collection_type: open
  name: PDFShift API Documentation account Convert API
  slug: open-pdfshift-convert-api
- collection_type: open
  name: PDFShift API Documentation account credits API
  slug: open-pdfshift-credits-api
- collection_type: open
  name: PDFShift API Documentation account details API
  slug: open-pdfshift-details-api
- collection_type: open
  name: PDFShift API Documentation account Invoices API
  slug: open-pdfshift-invoices-api
- collection_type: open
  name: PDFShift API Documentation account Logs API
  slug: open-pdfshift-logs-api
- collection_type: open
  name: PDFShift API Documentation account templates API
  slug: open-pdfshift-templates-api
- collection_type: open
  name: PDFShift API Documentation account usage API
  slug: open-pdfshift-usage-api
common:
- group: design
  href: https://artifacts.apis.io/pdfshift/rules/pdfshift-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfshift-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfshift/rules/pdfshift-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfshift-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfshift/json-ld/pdfshift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfshift-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfshift/vocabulary/pdfshift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfshift-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdfshift/data-model/pdfshift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfshift-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pdfshift/security/pdfshift-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pdfshift-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pdfshift/errors/pdfshift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfshift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdfshift/conformance/pdfshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfshift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdfshift/llms/pdfshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfshift-llms.txt
- group: other
  href: https://artifacts.apis.io/pdfshift/a2a/pdfshift-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pdfshift-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pdfshift/mcp/pdfshift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pdfshift-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pdfshift/well-known/pdfshift-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfshift-security.txt
- group: auth
  href: https://artifacts.apis.io/pdfshift/well-known/pdfshift-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfshift-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/pdfshift/well-known/pdfshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfshift-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfshift/hosts/pdfshift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pdfshift-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfshift/vendors/pdfshift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pdfshift-vendors.yml
- group: build
  href: https://artifacts.apis.io/pdfshift/packages/pdfshift-packages.yml
  title: ''
  type: SDKs
  url: packages/pdfshift-packages.yml
- group: build
  href: https://artifacts.apis.io/pdfshift/packages/pdfshift-packages.yml
  title: ''
  type: Packages
  url: packages/pdfshift-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfshift.io/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.pdfshift.io/
- group: start
  title: ''
  type: SignUp
  url: https://pdfshift.io/register/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfshift.io/legal/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.pdfshift.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pdfshift.io/api-reference/convert-to-pdf
- group: agent
  href: https://artifacts.apis.io/pdfshift/agentic-access/pdfshift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdfshift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pdfshift/security/pdfshift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfshift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfshift/security/pdfshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfshift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pdfshift/authentication/pdfshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdfshift-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pdfshift.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pdfshift.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pdfshift
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pdfshift-io
- group: company
  title: ''
  type: Blog
  url: https://pdfshift.io/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfshift.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pdfshift.io/
- group: other
  title: ''
  type: X
  url: https://x.com/pdfshift
- group: commercial
  href: https://artifacts.apis.io/pdfshift/plans/pdfshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfshift-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/pdfshift/finops/pdfshift-finops.yml
  title: ''
  type: FinOps
  url: finops/pdfshift-finops.yml
created: '2026-06-13'
description: PDFShift is an HTML to PDF conversion REST API that generates pixel-perfect PDFs from HTML and CSS using Chromium rendering. It supports custom headers, footers, watermarks, password protection, JavaScript execution, screenshot capture, webhook notifications, and direct export to Amazon S3 and Google Cloud Storage.
finops:
- has_sources: false
  method: generated
  name: PDFShift Finops
  primary_unit: ''
  service_category: ''
  slug: pdfshift-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pdfshift.png
json_schemas:
- name: Account
  property_count: 2
  slug: account
- name: BasicAuthForm
  property_count: 2
  slug: basicauthform
- name: ConvertForm
  property_count: 23
  slug: convertform
- name: CookieForm
  property_count: 4
  slug: cookieform
- name: Credits
  property_count: 2
  slug: credits
- name: CustomHeaderFooter
  property_count: 3
  slug: customheaderfooter
- name: Error
  property_count: 3
  slug: error
- name: Errors
  property_count: 3
  slug: errors
- name: ImageConvertForm
  property_count: 7
  slug: imageconvertform
- name: Invoices
  property_count: 2
  slug: invoices
- name: Log
  property_count: 2
  slug: log
- name: LogObject
  property_count: 11
  slug: logobject
- name: Logs
  property_count: 2
  slug: logs
- name: MarginForm
  property_count: 4
  slug: marginform
- name: Account
  property_count: 2
  slug: pdfshift-account
- name: ConvertForm
  property_count: 23
  slug: pdfshift-convert-form
- name: CustomHeaderFooter
  property_count: 3
  slug: pdfshift-custom-header-footer
- name: ImageConvertForm
  property_count: 7
  slug: pdfshift-image-convert-form
- name: Pricing
  property_count: 2
  slug: pdfshift-pricing
- name: WatermarkForm
  property_count: 12
  slug: pdfshift-watermark-form
- name: ProtectionForm
  property_count: 6
  slug: protectionform
- name: Template
  property_count: 2
  slug: template
- name: TemplateCreateForm
  property_count: 3
  slug: templatecreateform
- name: Templates
  property_count: 2
  slug: templates
- name: TemplateUpdateForm
  property_count: 2
  slug: templateupdateform
- name: WatermarkForm
  property_count: 12
  slug: watermarkform
- name: WebhookForm
  property_count: 4
  slug: webhookform
jsonld:
- class_count: 0
  name: Pdfshift Api Context
  property_count: 0
  slug: pdfshift-api
- class_count: 26
  name: Pdfshift Context
  property_count: 2
  slug: pdfshift-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.pdfshift.io over HTTP; 3 tools listed.
  name: PDFShift MCP Server
  slug: pdfshift
modified: '2026-06-13'
name: PDFShift
nav: Providers
network: true
overview: 'PDFShift publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Convert API, Credits API, and 7 more. Tagged areas include PDF, HTML to PDF, Document Conversion, Screenshots, and Chromium.


  The PDFShift catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  PDFShift''s developer surface includes support, signup flow, API reference, authentication, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: PDFShift Plans Pricing
  plan_count: 5
  slug: pdfshift-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: PDFShift Rate Limits
  slug: pdfshift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PDFShift — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pdfshift-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PDFShift API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: pdfshift-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.95
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 77.4
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 26.2
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 70.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdfshift/pdfshift-2026-06-20T191519.png
security:
- kind: authentication
  name: PDFShift Authentication
  slug: pdfshift-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PDFShift Domain Security
  slug: pdfshift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PDFShift Vulnerability Disclosure
  slug: pdfshift-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pdfshift
tags:
- PDF
- HTML to PDF
- Document Conversion
- Screenshots
- Chromium
- REST API
website: https://pdfshift.io/
---
