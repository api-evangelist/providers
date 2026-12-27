---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: 'Monolithos API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Monolithos API
  slug: monolithos-ai-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/monolithos-ai/capabilities/monolithos-ai-capability-edges.yml
  title: Monolithos Business Capability Map
  type: CapabilityMap
  url: capabilities/monolithos-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/monolithos-ai/plans/monolithos-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monolithos-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monolithos-ai/rules/monolithos-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/monolithos-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/monolithos-ai/vocabulary/monolithos-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monolithos-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monolithos-ai/conformance/monolithos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monolithos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monolithos-ai/llms/monolithos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monolithos-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/monolithos-ai/hosts/monolithos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monolithos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/monolithos-ai/vendors/monolithos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monolithos-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monolithos.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monolithos.ai/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://monolithos.ai/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://monolithos.ai/guides/best-local-first-ai-knowledge-management-tools/
- group: auth
  href: https://artifacts.apis.io/monolithos-ai/security/monolithos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monolithos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monolithos.ai/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.monolithos.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Monolithos provides a personal agent operating system that combines memory, AI, and task automation. Users own their data, set goals, and the platform connects across devices to act on their behalf, offering free trials, subscription plans, and integrations with tools like Obsidian. The service emphasizes data sovereignty, privacy, and user‑controlled memory, targeting individuals and enterprises seeking AI‑enhanced productivity.
layout: provider
modified: '2026-11-19'
name: Monolithos
nav: Providers
network: true
overview: 'Monolithos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Agent, Enterprise Tools, and Cross-Platform.


  The Monolithos catalog on APIs.io includes 1 Spectral governance ruleset.


  Monolithos'' developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: Monolithos Plans Pricing
  plan_count: 4
  slug: monolithos-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Monolithos API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: monolithos-ai-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 12.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 9.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Monolithos Domain Security
  slug: monolithos-ai-domain-security
  summary_line: TLSv1.3
slug: monolithos-ai
tags:
- Personal Agent
- Enterprise Tools
- Cross-Platform
website: https://monolithos.ai/
---
