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
    agent_skills: false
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
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sahifa Agentic Access
  operation_count: 4
  slug: sahifa-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.sahifa.dev
  baseurl_source: declared
  description: HTML or a URL to PDF, PDFShift v3 compatible
  name: Sahifa PDF API
  phrasing_intents:
  - id: convertPdf
    intent: Convert HTML or a URL to PDF
    question: How do I turn a web page into a PDF?
  phrasing_ops: 1
  slug: sahifa-pdf-api
- baseURL: https://api.sahifa.dev
  baseurl_source: declared
  description: Screenshots of a URL or HTML, ScreenshotOne compatible
  name: Sahifa Screenshots API
  phrasing_intents:
  - id: takeScreenshot
    intent: Take a screenshot of a URL or HTML
    question: How do I capture a screenshot of a public website?
  - id: takeScreenshotPost
    intent: Take a screenshot of long HTML
    question: How do I screenshot a long HTML document that won't fit in a URL?
  phrasing_ops: 2
  slug: sahifa-screenshots-api
- baseURL: https://api.sahifa.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Service health
  name: Sahifa Status API
  phrasing_intents:
  - id: health
    intent: Check the rendering service status
    question: Is the Sahifa rendering service up and running?
  phrasing_ops: 1
  slug: sahifa-status-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/sahifa/plans/sahifa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sahifa-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sahifa/agentic-access/sahifa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sahifa-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sahifa/rules/sahifa-rules.yml
  title: ''
  type: Spectral
  url: rules/sahifa-rules.yml
- group: design
  href: https://artifacts.apis.io/sahifa/json-ld/sahifa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sahifa-context.jsonld
- group: design
  href: https://artifacts.apis.io/sahifa/vocabulary/sahifa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sahifa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sahifa/data-model/sahifa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sahifa-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sahifa/changelog/sahifa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sahifa-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sahifa/authentication/sahifa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sahifa-authentication.yml
- group: design
  href: https://artifacts.apis.io/sahifa/errors/sahifa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sahifa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sahifa/conformance/sahifa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sahifa-conformance.yml
- group: other
  href: https://artifacts.apis.io/sahifa/hosts/sahifa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sahifa-hosts.yml
- group: build
  href: https://artifacts.apis.io/sahifa/packages/sahifa-packages.yml
  title: ''
  type: SDKs
  url: packages/sahifa-packages.yml
- group: build
  href: https://artifacts.apis.io/sahifa/packages/sahifa-packages.yml
  title: ''
  type: Packages
  url: packages/sahifa-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sahifa.dev/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sahifa.dev/en/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://sahifa.dev/en/docs/changelog
- group: auth
  href: https://artifacts.apis.io/sahifa/security/sahifa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sahifa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sahifa.dev/en/
- group: docs
  title: ''
  type: Documentation
  url: https://sahifa.dev/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sahifa.dev/en/docs/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://sahifa.dev/en/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://sahifa.dev/en/contact
- group: agent
  href: https://artifacts.apis.io/sahifa/llms/sahifa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sahifa-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://sahifa.dev/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/5fFpK4UvT9
- group: auth
  title: ''
  type: Compliance
  url: https://sahifa.dev/en/docs/compliance
- group: other
  title: ''
  type: DataResidency
  url: https://sahifa.dev/en/data-residency
- group: commercial
  href: https://artifacts.apis.io/sahifa/terms/sahifa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sahifa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sahifa/privacy/sahifa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sahifa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sahifa/eligibility/sahifa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sahifa-eligibility.yml
created: '2026-09-28'
description: Sahifa provides a PDF and screenshot API hosted in Saudi Arabia, converting HTML to PDF and web pages to images. It runs on Oracle Cloud in Jeddah, ensuring data never leaves the Kingdom. The service offers a free sandbox tier and paid plans for businesses needing secure, localized document rendering.
finops:
- has_sources: true
  method: derived
  name: Sahifa Finops
  primary_unit: render
  service_category: ''
  slug: sahifa-finops
  template: false
jsonld:
- class_count: 1
  name: Sahifa Context
  property_count: 2
  slug: sahifa-context
layout: provider
modified: '2026-10-08'
name: Sahifa
nav: Providers
network: true
overview: 'Sahifa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: PDF API, Screenshots API, and Status API. Tagged areas include Company, PDF, Screenshots, Saudi Arabia, and Cloud.


  The Sahifa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sahifa''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 23 more developer resources.'
plans:
- name: Sahifa Plans Pricing
  plan_count: 4
  slug: sahifa-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Sahifa API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: sahifa-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 15.1
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.51
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sahifa/sahifa-2026-10-11T125502.png
security:
- kind: authentication
  name: Sahifa Authentication
  slug: sahifa-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Sahifa Domain Security
  slug: sahifa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sahifa
tags:
- Company
- PDF
- Screenshots
- Saudi Arabia
- Cloud
website: https://sahifa.dev/en/
---
