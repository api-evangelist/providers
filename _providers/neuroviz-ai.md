---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.neuroviz.ai
  baseurl_source: declared
  description: 'NeuroViz API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NeuroViz API
  slug: neuroviz-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/neuroviz-ai/capabilities/neuroviz-ai-capability-edges.yml
  title: NeuroViz Business Capability Map
  type: CapabilityMap
  url: capabilities/neuroviz-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/neuroviz-ai/plans/neuroviz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuroviz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neuroviz-ai/rules/neuroviz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/neuroviz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/neuroviz-ai/json-ld/neuroviz-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neuroviz-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/neuroviz-ai/vocabulary/neuroviz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neuroviz-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neuroviz-ai/data-model/neuroviz-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neuroviz-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/neuroviz-ai/security/neuroviz-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neuroviz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neuroviz-ai/authentication/neuroviz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuroviz-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/neuroviz-ai/conformance/neuroviz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuroviz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neuroviz-ai/llms/neuroviz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuroviz-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/neuroviz-ai/well-known/neuroviz-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neuroviz-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/neuroviz-ai/well-known/neuroviz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuroviz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuroviz-ai/hosts/neuroviz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuroviz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuroviz-ai/vendors/neuroviz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuroviz-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuroviz.ai/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://neuroviz.ai/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuroviz.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://neuroviz.ai/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://neuroviz.ai/guides/shopify-app/
- group: company
  title: ''
  type: Blog
  url: https://neuroviz.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://neuroviz.ai/api-docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://neuroviz.ai/api-docs/quickstart/
- group: auth
  href: https://artifacts.apis.io/neuroviz-ai/security/neuroviz-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neuroviz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neuroviz-ai/security/neuroviz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuroviz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuroviz.ai/
coverage:
  checked: '2026-11-19'
  detail: Provider documentation is HTML pages without a downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://neuroviz.ai/api-docs/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NeuroViz provides AI-powered jewelry photography tools that automatically retouch and enhance product images, delivering studio-quality visuals in seconds. Founded by four experts in photography, engineering, marketing, and finance, the company serves jewelry businesses worldwide with a suite of tools including AI retouching, virtual try‑on, and product photography automation. NeuroViz operates on a pay‑as‑you‑go model with transparent pricing and offers a free credit trial for new users.
image: https://cms.neuroviz.ai/uploads/Screenshot_2026_02_20_at_12_28_20_AM_f04909b98b.jpg
json_schemas:
- name: GetApiV1BalanceResponse
  property_count: 5
  slug: neuroviz-ai-get-api-v1-balance-response
- name: GetApiV1RunsResponse
  property_count: 4
  slug: neuroviz-ai-get-api-v1-runs-response
- name: GetApiV1RunsRunidDownloadResponse
  property_count: 3
  slug: neuroviz-ai-get-api-v1-runs-runid-download-response
- name: GetApiV1RunsRunidResponse
  property_count: 13
  slug: neuroviz-ai-get-api-v1-runs-runid-response
- name: PostApiV1RunRequest
  property_count: 3
  slug: neuroviz-ai-post-api-v1-run-request
- name: PostRunRequest
  property_count: 3
  slug: neuroviz-ai-post-run-request
jsonld:
- class_count: 10
  name: Neuroviz Ai Context
  property_count: 29
  slug: neuroviz-ai-context
layout: provider
modified: '2026-11-19'
name: NeuroViz
nav: Providers
network: true
overview: 'NeuroViz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Photography, Jewelry, and Software-as-a-Service.


  The NeuroViz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NeuroViz''s developer surface includes authentication, support, pricing, documentation, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: NeuroViz Plans Pricing
  plan_count: 6
  slug: neuroviz-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: NeuroViz API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: neuroviz-ai-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 39.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 41.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NeuroViz Authentication
  slug: neuroviz-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NeuroViz Domain Security
  slug: neuroviz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NeuroViz Vulnerability Disclosure
  slug: neuroviz-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: neuroviz-ai
tags:
- Company
- Artificial Intelligence
- Photography
- Jewelry
- Software-as-a-Service
website: https://neuroviz.ai/
---
