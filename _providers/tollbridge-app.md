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
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Tollbridge Agentic Access
  operation_count: 98
  slug: tollbridge-app-agentic-access
  summary_line: 98 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.tollbridge.app
  baseurl_source: declared
  description: The paid API from Tollbridge — 20 operation(s) for paid.
  name: Tollbridge Paid API
  slug: tollbridge-app-paid-api
- baseURL: https://api.tollbridge.app
  baseurl_source: declared
  description: The platform API from Tollbridge — 70 operation(s) for platform.
  name: Tollbridge Platform API
  slug: tollbridge-app-platform-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/tollbridge-app/capabilities/tollbridge-app-capability-edges.yml
  title: Tollbridge Business Capability Map
  type: CapabilityMap
  url: capabilities/tollbridge-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tollbridge-app/agentic-access/tollbridge-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tollbridge-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tollbridge-app/plans/tollbridge-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tollbridge-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tollbridge-app/rules/tollbridge-app-rules.yml
  title: ''
  type: Spectral
  url: rules/tollbridge-app-rules.yml
- group: design
  href: https://artifacts.apis.io/tollbridge-app/json-ld/tollbridge-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tollbridge-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/tollbridge-app/vocabulary/tollbridge-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tollbridge-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tollbridge-app/data-model/tollbridge-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tollbridge-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/tollbridge-app/errors/tollbridge-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tollbridge-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tollbridge-app/conformance/tollbridge-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tollbridge-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tollbridge-app/llms/tollbridge-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tollbridge-app-llms.txt
- group: other
  href: https://artifacts.apis.io/tollbridge-app/hosts/tollbridge-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tollbridge-app-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tollbridge.app/pricing
- group: auth
  href: https://artifacts.apis.io/tollbridge-app/security/tollbridge-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tollbridge-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tollbridge.app/
created: '2026-11-26'
description: Tollbridge provides a platform that publishes probabilities for crypto‑related questions, offering a public record of outcomes. Users can pose measurable questions, receive a probability with confidence and data age, and compare their call against the house’s frozen answer. The service includes free credits, a ladder of intelligence levels, and detailed market data, all accessible via a public API and web interface.
jsonld:
- class_count: 3
  name: Tollbridge App Context
  property_count: 32
  slug: tollbridge-app-context
layout: provider
modified: '2026-11-26'
name: Tollbridge
nav: Providers
network: true
overview: 'Tollbridge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Paid API and Platform API. Tagged areas include Company, Cryptocurrency, Probabilities, Data, and Analytics.


  The Tollbridge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tollbridge''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Tollbridge Plans Pricing
  plan_count: 4
  slug: tollbridge-app-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Tollbridge API Rules
  rule_count: 34
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 3
  slug: tollbridge-app-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 52.6
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tollbridge Domain Security
  slug: tollbridge-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tollbridge-app
tags:
- Company
- Cryptocurrency
- Probabilities
- Data
- Analytics
website: https://tollbridge.app/
---
