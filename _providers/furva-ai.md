---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Furva provides an AI‑powered API for interpreting veterinary lab results. Developers obtain a free API key and can call tools like interpret_lab_report, get_biomarker_info, and suggest_retest_timing.
  name: Furva API
  slug: furva-api
- baseURL: https://mcp.furva.ai
  baseurl_source: declared
  description: 'Furva API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Furva API
  slug: furva-ai-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/furva-ai/plans/furva-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/furva-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/furva-ai/rules/furva-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/furva-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/furva-ai/json-ld/furva-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/furva-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/furva-ai/vocabulary/furva-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/furva-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/furva-ai/data-model/furva-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/furva-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/furva-ai/conformance/furva-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/furva-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/furva-ai/llms/furva-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/furva-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/furva-ai/well-known/furva-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/furva-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/furva-ai/hosts/furva-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/furva-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/furva-ai/vendors/furva-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/furva-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.furva.ai/signup
- group: auth
  href: https://artifacts.apis.io/furva-ai/security/furva-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/furva-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://furva.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.furva.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://app.furva.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.furva.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.furva.ai/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.furva.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.furva.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.furva.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.furva.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.furva.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/furva-ai/workspace
coverage:
  checked: '2026-11-09'
  detail: Developer portal pages render via JavaScript and redirect to sign‑in, preventing access to a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.furva.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Furva provides an AI‑powered platform that helps pet owners understand veterinary lab results. Users upload bloodwork PDFs, and the system analyzes 50 vetted biomarkers for dogs and cats, offering clear explanations, trend tracking, and actionable insights. The service is veterinarian‑reviewed, aims to improve vet visits, and includes tools like a kidney explorer and a comprehensive health dashboard.
image: https://static.wixstatic.com/media/d06583_eaac75e0bb7c4cfc8cea55592113b3ad~mv2.png/v1/fill/w_1200,h_630,al_c/d06583_eaac75e0bb7c4cfc8cea55592113b3ad~mv2.png
json_schemas:
- name: PostFunctionsV1McpRequest
  property_count: 9
  slug: furva-ai-post-functions-v1-mcp-request
- name: PostFunctionsV1McpResponse
  property_count: 10
  slug: furva-ai-post-functions-v1-mcp-response
jsonld:
- class_count: 2
  name: Furva Ai Context
  property_count: 17
  slug: furva-ai-context
layout: provider
modified: '2026-11-09'
name: Furva
nav: Providers
network: true
overview: 'Furva is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Health, Artificial Intelligence, Veterinary, Biomarkers, and Health Analytics.


  The Furva catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Furva''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Furva Plans Pricing
  plan_count: 2
  slug: furva-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Furva API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: furva-ai-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/furva-ai/furva-ai-2026-12-08T211126.png
security:
- kind: domain-security
  name: Furva Domain Security
  slug: furva-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: furva-ai
tags:
- Pet Health
- Artificial Intelligence
- Veterinary
- Biomarkers
- Health Analytics
website: https://furva.ai/
---
