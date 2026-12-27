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
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: html2img-com Agentic Access
  operation_count: 5
  slug: html2img-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- description: Convert HTML, CSS or URLs to PNG or PDF via a REST API.
  name: HTML to Image API
  slug: html-to-image-api
- baseURL: https://app.html2img.com/api
  baseurl_source: declared
  description: Read the plan and credit balance behind a key. Costs nothing.
  name: html2img-com Account API
  slug: html2img-com-account-api
- baseURL: https://app.html2img.com/api
  baseurl_source: declared
  description: Render markup you generate yourself into an image or PDF.
  name: html2img-com HTML rendering API
  phrasing_intents:
  - id: renderHtml
    intent: Render HTML to a PNG or PDF
    question: How do I turn a complete HTML document into a PNG image?
  phrasing_ops: 1
  slug: html2img-com-html-rendering-api
- baseURL: https://app.html2img.com/api
  baseurl_source: declared
  description: Capture a public URL in a real browser.
  name: html2img-com Screenshots API
  slug: html2img-com-screenshots-api
- baseURL: https://app.html2img.com/api
  baseurl_source: declared
  description: Post a JSON payload to a named design and skip writing markup.
  name: html2img-com Templates API
  slug: html2img-com-templates-api
artifact_total: 21
asyncapis:
- description: ''
  name: Html2Img Com Webhooks
  slug: html2img-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/html2img-com/rules/html2img-com-rules.yml
  title: ''
  type: Spectral
  url: rules/html2img-com-rules.yml
- group: design
  href: https://artifacts.apis.io/html2img-com/json-ld/html2img-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/html2img-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/html2img-com/vocabulary/html2img-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/html2img-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/html2img-com/asyncapi/html2img-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/html2img-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/html2img-com/conformance/html2img-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/html2img-com-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://html2img.com/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://html2img.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/html2img-com/plans/html2img-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/html2img-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/html2img-com/data-model/html2img-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/html2img-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/html2img-com/authentication/html2img-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/html2img-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/html2img-com/errors/html2img-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/html2img-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/html2img-com/llms/html2img-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/html2img-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/html2img-com/well-known/html2img-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/html2img-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/html2img-com/hosts/html2img-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/html2img-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/html2img-com/vendors/html2img-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/html2img-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/html2img-com/packages/html2img-com-packages.yml
  title: ''
  type: SDKs
  url: packages/html2img-com-packages.yml
- group: build
  href: https://artifacts.apis.io/html2img-com/packages/html2img-com-packages.yml
  title: ''
  type: Packages
  url: packages/html2img-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://html2img.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://html2img.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.html2img.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/html2img/
- group: auth
  href: https://artifacts.apis.io/html2img-com/security/html2img-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/html2img-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://html2img.com/
- group: docs
  title: ''
  type: Documentation
  url: https://html2img.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://html2img.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/html2img-com/terms/html2img-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/html2img-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/html2img-com/privacy/html2img-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/html2img-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/html2img-com/eligibility/html2img-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/html2img-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/html2img-com/data-license/html2img-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/html2img-com-data-license.yml
created: '2026-10-30'
description: HTML to Image provides a REST API that converts HTML, CSS, or any public URL into PNG images or PDF documents using real headless Chrome. It offers a free tier with 50 renders, multiple language guides, and named templates for invoices, social cards, and more, targeting developers needing on‑demand screenshot or PDF generation.
finops:
- has_sources: true
  method: derived
  name: html2img-com Finops
  primary_unit: subscription
  service_category: ''
  slug: html2img-com-finops
  template: false
image: https://html2img.com/og/home.png
json_schemas:
- name: Account
  property_count: 7
  slug: html2img-com-account
- name: Health
  property_count: 2
  slug: html2img-com-health
- name: HtmlRequest
  property_count: 11
  slug: html2img-com-html-request
- name: ScreenshotRequest
  property_count: 12
  slug: html2img-com-screenshot-request
- name: TemplateRequest
  property_count: 2
  slug: html2img-com-template-request
jsonld:
- class_count: 8
  name: Html2Img Com Context
  property_count: 30
  slug: html2img-com-context
layout: provider
modified: '2026-10-30'
name: html2img-com
nav: Providers
network: true
overview: 'html2img-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, HTML rendering API, Screenshots API, and 2 more. Tagged areas include Company, Screenshots, PDF, Rendering, and Headless Chrome.


  The html2img-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  html2img-com''s developer surface includes getting-started guide, API reference, authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: html2img-com Plans Pricing
  plan_count: 7
  slug: html2img-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: html2img-com API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: html2img-com-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/html2img-com/html2img-com-2026-11-03T133504.png
security:
- kind: authentication
  name: html2img-com Authentication
  slug: html2img-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: html2img-com Domain Security
  slug: html2img-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: render-html
  slug: html2img-com-render-html
  url: https://artifacts.apis.io/html2img-com/skills/html2img-com-render-html.md
- name: render-template
  slug: html2img-com-render-template
  url: https://artifacts.apis.io/html2img-com/skills/html2img-com-render-template.md
- name: screenshot-url
  slug: html2img-com-screenshot-url
  url: https://artifacts.apis.io/html2img-com/skills/html2img-com-screenshot-url.md
slug: html2img-com
tags:
- Company
- Screenshots
- PDF
- Rendering
- Headless Chrome
website: https://html2img.com/
---
