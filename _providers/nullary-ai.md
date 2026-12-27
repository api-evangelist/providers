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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    operation_distinctiveness: distinct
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.nullary.ai
  baseurl_source: declared
  description: 'Nullary API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nullary API
  slug: nullary-ai-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/nullary-ai/capabilities/nullary-ai-capability-edges.yml
  title: Nullary Business Capability Map
  type: CapabilityMap
  url: capabilities/nullary-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/nullary-ai/plans/nullary-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nullary-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nullary-ai/rules/nullary-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nullary-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nullary-ai/vocabulary/nullary-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nullary-ai-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nullary.ai/security
- group: auth
  href: https://artifacts.apis.io/nullary-ai/security/nullary-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nullary-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nullary-ai/conformance/nullary-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nullary-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nullary-ai/llms/nullary-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nullary-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nullary-ai/hosts/nullary-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nullary-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nullary-ai/vendors/nullary-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nullary-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://nullary.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://nullary.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://nullary.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nullary.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/nullary-ai/security/nullary-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nullary-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nullary-ai/security/nullary-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nullary-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nullary-ai/security/nullary-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nullary-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nullary.ai/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at standard endpoints on api.nullary.ai.
  evidence:
  - status: 404
    url: https://api.nullary.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nullary provides negative results intelligence for drug discovery, aggregating public database records of failed compounds, trials, CRISPR screens, antibodies, and more into a queryable layer with full provenance. Their platform offers free tier access via an MCP server, enabling researchers to incorporate millions of negative findings into ML models and decision-making, democratizing data traditionally held by big pharma.
image: https://nullary.ai/opengraph-image?98c083ce3cf6e050
layout: provider
modified: '2026-11-19'
name: Nullary
nav: Providers
network: true
overview: 'Nullary is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Drug Discovery, Negative Results, and MCP Server.


  The Nullary catalog on APIs.io includes 1 Spectral governance ruleset.


  Nullary''s developer surface includes pricing, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Nullary Plans Pricing
  plan_count: 4
  slug: nullary-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Nullary API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: nullary-ai-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 29.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 30.1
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nullary Domain Security
  slug: nullary-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Nullary Vulnerability Disclosure
  slug: nullary-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nullary Trust Center
  slug: nullary-ai-trust-center
  summary_line: HIPAA, GDPR
slug: nullary-ai
tags:
- Drug Discovery
- Negative Results
- MCP Server
website: https://nullary.ai/
---
