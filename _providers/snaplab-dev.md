---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: snaplab-dev Agentic Access
  operation_count: 21
  slug: snaplab-dev-agentic-access
  summary_line: 21 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://snaplab.dev
  baseurl_source: declared
  description: API keys, plan and usage.
  name: snaplab-dev Account API
  slug: snaplab-dev-account-api
- baseURL: https://snaplab.dev
  baseurl_source: declared
  description: Stripe checkout, portal and webhook.
  name: snaplab-dev Billing API
  slug: snaplab-dev-billing-api
- baseURL: https://snaplab.dev
  baseurl_source: declared
  description: Stored renders, served from public `/i/c/{id}` URLs.
  name: snaplab-dev Captures API
  slug: snaplab-dev-captures-api
- baseURL: https://snaplab.dev
  baseurl_source: declared
  description: Key-less public endpoints behind the free tool pages.
  name: snaplab-dev Free tools API
  slug: snaplab-dev-free-tools-api
- baseURL: https://snaplab.dev
  baseurl_source: declared
  description: Turn URLs and HTML into images and PDFs.
  name: snaplab-dev Rendering API
  slug: snaplab-dev-rendering-api
- baseURL: https://snaplab.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated service health.
  name: snaplab-dev System API
  slug: snaplab-dev-system-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/snaplab-dev/capabilities/snaplab-dev-capability-edges.yml
  title: snaplab-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/snaplab-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snaplab-dev/agentic-access/snaplab-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snaplab-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/snaplab-dev/rules/snaplab-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/snaplab-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/snaplab-dev/json-ld/snaplab-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snaplab-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/snaplab-dev/vocabulary/snaplab-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snaplab-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snaplab-dev/data-model/snaplab-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snaplab-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/snaplab-dev/errors/snaplab-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snaplab-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snaplab-dev/conformance/snaplab-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snaplab-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snaplab-dev/llms/snaplab-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snaplab-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/snaplab-dev/hosts/snaplab-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snaplab-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/snaplab-dev/vendors/snaplab-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snaplab-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/snaplab-dev/packages/snaplab-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/snaplab-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/snaplab-dev/packages/snaplab-dev-packages.yml
  title: ''
  type: Packages
  url: packages/snaplab-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/snaplab-dev/authentication/snaplab-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snaplab-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/snaplab-dev/security/snaplab-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snaplab-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snaplab.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://snaplab.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://snaplab.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://snaplab.dev/docs#quickstart
- group: company
  title: ''
  type: Blog
  url: https://snaplab.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snaplab.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snaplab.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/snaplab-dev/terms/snaplab-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snaplab-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snaplab-dev/privacy/snaplab-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snaplab-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snaplab-dev/eligibility/snaplab-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snaplab-dev-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://snaplab.dev/openapi.json
  - status: 401
    url: https://snaplab.dev/mcp
  - status: 200
    url: https://snaplab.dev/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Snaplab provides a screenshot, PDF, and Open Graph image generation API. It renders web pages via real Chromium, offering options like full‑page capture, ad blocking, dark mode, mobile emulation, and signed URLs. The service includes free tools, rate‑limited free tier, and paid plans for higher volume, targeting developers needing visual QA, social previews, invoices, and archived page snapshots.
image: https://snaplab.dev/og.png
json_schemas:
- name: ApiKey
  property_count: 6
  slug: snaplab-dev-api-key
- name: CaptureRequest
  property_count: 34
  slug: snaplab-dev-capture-request
- name: Capture
  property_count: 22
  slug: snaplab-dev-capture
- name: HostedRender
  property_count: 8
  slug: snaplab-dev-hosted-render
- name: ImageOptions
  property_count: 14
  slug: snaplab-dev-image-options
- name: RenderOptions
  property_count: 32
  slug: snaplab-dev-render-options
jsonld:
- class_count: 10
  name: Snaplab Dev Context
  property_count: 64
  slug: snaplab-dev-context
layout: provider
modified: '2026-10-31'
name: snaplab-dev
nav: Providers
network: true
overview: 'snaplab-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Billing API, Captures API, and 3 more. Tagged areas include Company, Screenshots, PDF, and Open Graph.


  The snaplab-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  snaplab-dev''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 20 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: snaplab-dev API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: snaplab-dev-rules
score:
  band: developing
  composite: 41.7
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
    base: 41.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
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
screenshot: https://apis.io/screenshots/snaplab-dev/snaplab-dev-2026-11-03T143407.png
security:
- kind: authentication
  name: snaplab-dev Authentication
  slug: snaplab-dev-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: snaplab-dev Domain Security
  slug: snaplab-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: snaplab-dev
tags:
- Company
- Screenshots
- PDF
- Open Graph
website: https://snaplab.dev/
---
