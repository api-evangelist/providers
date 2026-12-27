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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sejda Agentic Access
  operation_count: 1
  slug: sejda-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Sejda's full PDF task catalog - merge, split, compress, convert (Office/HTML to PDF, PDF to images), edit, watermark, OCR, and fill forms - delivered as online (browser) and desktop applications. Thes
  name: Sejda PDF Tools (Web and Desktop)
  slug: sejda-pdf-tools
- description: Open-source (AGPLv3) Java library for PDF manipulation - merge, split, rotate, encrypt, watermark, and more - built on SAMBox (a maintained PDFBox fork). This is an embeddable code library, not a host
  name: Sejda SDK
  slug: sejda-sdk
- description: Command-line shell over the Sejda SDK for running PDF tasks (merge, split, etc.) from a terminal or scripts. Requires a Java runtime. A commercial sejda-console-pro build exists. This is a local CLI t
  name: Sejda Console
  slug: sejda-console
- baseURL: https://api.sejda.com/v2
  baseurl_source: declared
  description: The HTML to PDF API from Sejda — 1 operation(s) for html to pdf.
  name: Sejda HTML to PDF API
  slug: sejda-html-to-pdf-api
artifact_total: 16
collections:
- collection_type: open
  name: Sejda HTML to PDF API
  slug: open-sejda-html-to-pdf-api
- collection_type: open
  name: Sejda HTML to PDF API
  slug: open-sejda
common:
- group: design
  href: https://artifacts.apis.io/sejda/rules/sejda-rules.yml
  title: ''
  type: Spectral
  url: rules/sejda-rules.yml
- group: design
  href: https://artifacts.apis.io/sejda/json-ld/sejda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sejda-context.jsonld
- group: design
  href: https://artifacts.apis.io/sejda/vocabulary/sejda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sejda-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sejda/data-model/sejda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sejda-data-model.yml
- group: design
  href: https://artifacts.apis.io/sejda/errors/sejda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sejda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sejda/conformance/sejda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sejda-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sejda/well-known/sejda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sejda-security.txt
- group: agent
  href: https://artifacts.apis.io/sejda/well-known/sejda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sejda-well-known.yml
- group: other
  href: https://artifacts.apis.io/sejda/hosts/sejda-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sejda-hosts.yml
- group: build
  href: https://artifacts.apis.io/sejda/integrations/sejda-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sejda-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sejda/vendors/sejda-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sejda-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sejda.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sejda.com/
- group: auth
  title: ''
  type: Security
  url: https://www.sejda.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sejda.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sejda.com/press
- group: start
  title: ''
  type: Login
  url: https://www.sejda.com/login
- group: agent
  href: https://artifacts.apis.io/sejda/agentic-access/sejda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sejda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sejda/security/sejda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sejda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sejda/security/sejda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sejda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sejda/authentication/sejda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sejda-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sejda-pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sejda
- group: company
  title: ''
  type: Website
  url: https://www.sejda.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.sejda.com/developers
- group: commercial
  href: https://artifacts.apis.io/sejda/plans/sejda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sejda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sejda/rate-limits/sejda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sejda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sejda/finops/sejda-finops.yml
  title: ''
  type: FinOps
  url: finops/sejda-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sejda.com/blog/rss
coverage:
  checked: '2026-12-23'
  detail: The developer portal provides only HTML documentation without a machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.sejda.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-25'
description: Sejda provides online and desktop tools for editing and manipulating PDF documents - merge, split, compress, convert, edit, watermark, OCR, and fill forms. Its only documented hosted REST API is the HTML-to-PDF conversion API at api.sejda.com; the broader merge/split/OCR task set is delivered through the web and desktop apps and through the open-source Sejda SDK and sejda-console (Java, AGPLv3), not a hosted task API.
finops:
- has_sources: true
  method: generated
  name: Sejda Finops
  primary_unit: ''
  service_category: Document Management
  slug: sejda-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sejda.png
json_schemas:
- name: HtmlToPdfRequest
  property_count: 16
  slug: sejda-html-to-pdf-request
jsonld:
- class_count: 1
  name: Sejda Context
  property_count: 16
  slug: sejda-context
layout: provider
modified: '2026-06-25'
name: Sejda
nav: Providers
network: true
overview: 'Sejda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including HTML to PDF API, and 3 more. Tagged areas include PDF, Document Conversion, HTML to PDF, PDF Editing, and OCR.


  The Sejda catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sejda''s developer surface includes authentication, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: Sejda Plans Pricing
  plan_count: 9
  slug: sejda-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Sejda Rate Limits
  slug: sejda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Sejda API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: sejda-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.6
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 67.3
    developer_ergonomics: 24.4
    discoverability: 69.6
    operational_transparency: 35.7
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sejda/sejda-2026-09-02T154811.png
security:
- kind: authentication
  name: Sejda Authentication
  slug: sejda-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sejda Domain Security
  slug: sejda-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sejda Vulnerability Disclosure
  slug: sejda-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sejda
tags:
- PDF
- Document Conversion
- HTML to PDF
- PDF Editing
- OCR
website: https://www.sejda.com
---
