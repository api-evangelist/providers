---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.esheria.ai
  baseurl_source: declared
  description: 'Esheria API as documented publicly: 24 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Esheria API
  slug: esheria-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/esheria-ai/capabilities/esheria-ai-capability-edges.yml
  title: Esheria Business Capability Map
  type: CapabilityMap
  url: capabilities/esheria-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/esheria-ai/rate-limits/esheria-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/esheria-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/esheria-ai/plans/esheria-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esheria-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/esheria-ai/rules/esheria-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/esheria-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/esheria-ai/json-ld/esheria-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esheria-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/esheria-ai/vocabulary/esheria-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esheria-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esheria-ai/data-model/esheria-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esheria-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/esheria-ai/cli/esheria-ai-cli.yml
  title: ''
  type: CLI
  url: cli/esheria-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/esheria-ai/changelog/esheria-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/esheria-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/esheria-ai/conventions/esheria-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/esheria-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/esheria-ai/conventions/esheria-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/esheria-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/esheria-ai/authentication/esheria-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esheria-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/esheria-ai/conformance/esheria-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esheria-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esheria-ai/llms/esheria-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esheria-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/esheria-ai/a2a/esheria-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/esheria-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/esheria-ai/well-known/esheria-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esheria-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/esheria-ai/hosts/esheria-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esheria-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/esheria-ai/vendors/esheria-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esheria-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/esheria-ai/security/esheria-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esheria-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esheria.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.esheria.ai/api-reference/operations/healthz
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.esheria.ai/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.esheria.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.esheria.ai/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.esheria.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://esheria.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esheria.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://esheria.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esheria.ai/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.esheria.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.esheria.ai/.well-known/skills/index.json
created: '2026-11-07'
description: Esheria provides citation‑backed legal research across 30 jurisdictions, a legal operating system for African teams, and a global regulatory intelligence API. It offers AI‑driven analysis, compliance monitoring, and workflow automation to help organizations navigate complex legal landscapes efficiently. The platform emphasizes data privacy, security, and transparent model usage, ensuring that customer data is not used to train foundation models.
image: https://esheria.ai/assets/og/default.png
json_schemas:
- name: GetApiV1BillingPlansResponse
  property_count: 4
  slug: esheria-ai-get-api-v1-billing-plans-response
- name: GetApiV1DomainPacksResponse
  property_count: 12
  slug: esheria-ai-get-api-v1-domain-packs-response
- name: GetMcpResponse
  property_count: 3
  slug: esheria-ai-get-mcp-response
- name: PostApiV1DomainPacksPackidApplicabilityCheckRequest
  property_count: 3
  slug: esheria-ai-post-api-v1-domain-packs-packid-applicability-check-request
- name: PostApiV1RegulatoryMonitoringSourceWatchesRequest
  property_count: 5
  slug: esheria-ai-post-api-v1-regulatory-monitoring-source-watches-request
- name: PostUkpgaUkpgaidIdContentsRequest
  property_count: 5
  slug: esheria-ai-post-ukpga-ukpgaid-id-contents-request
jsonld:
- class_count: 15
  name: Esheria Ai Context
  property_count: 26
  slug: esheria-ai-context
layout: provider
modified: '2026-11-07'
name: Esheria
nav: Providers
network: true
overview: 'Esheria is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal AI, Regulatory Intelligence, Africa, and Compliance.


  The Esheria catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Esheria''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, pricing, and 24 more developer resources.'
plans:
- name: Esheria Plans Pricing
  plan_count: 5
  slug: esheria-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Esheria Rate Limits
  slug: esheria-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Esheria API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 2
  slug: esheria-ai-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 46.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Esheria Authentication
  slug: esheria-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Esheria Domain Security
  slug: esheria-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esheria-ai
tags:
- Company
- Legal AI
- Regulatory Intelligence
- Africa
- Compliance
website: https://esheria.ai/
---
