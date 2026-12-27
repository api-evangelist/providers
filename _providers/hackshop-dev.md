---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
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
    openapi_examples: verified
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hackshop Agentic Access
  operation_count: 2
  slug: hackshop-dev-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.hackshop.dev
  baseurl_source: declared
  description: The Plan API from Hackshop — 1 operation(s) for plan.
  name: Hackshop Plan API
  slug: hackshop-dev-plan-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/hackshop-dev/agentic-access/hackshop-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hackshop-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hackshop-dev/rules/hackshop-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/hackshop-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/hackshop-dev/json-ld/hackshop-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hackshop-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/hackshop-dev/vocabulary/hackshop-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hackshop-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hackshop-dev/data-model/hackshop-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hackshop-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/hackshop-dev/errors/hackshop-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hackshop-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hackshop-dev/conformance/hackshop-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hackshop-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hackshop-dev/llms/hackshop-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackshop-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/hackshop-dev/a2a/hackshop-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hackshop-dev-a2a.yml
- group: other
  href: https://artifacts.apis.io/hackshop-dev/hosts/hackshop-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hackshop-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/hackshop-dev/vendors/hackshop-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hackshop-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hackshop.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hackshop.dev/privacy
- group: auth
  href: https://artifacts.apis.io/hackshop-dev/security/hackshop-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackshop-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hackshop.dev/
created: '2026-11-10'
description: Hackshop is an open-source platform that helps people and AI agents build physical gadgets. It provides board selection, parts sourcing, step‑by‑step assembly instructions, and integrates with Meta’s Muse AI agent. The service is free, offers hardware templates for dozens of ESP32 and Raspberry Pi boards, and includes a community‑driven parts marketplace. Users can create, share, and run builds directly in the browser, with optional sign‑in for syncing across devices.
image: https://www.hackshop.dev/opengraph-image?bb9f517055af2e1f
json_schemas:
- name: PlanRequest
  property_count: 8
  slug: hackshop-dev-plan-request
- name: PlanResponse
  property_count: 12
  slug: hackshop-dev-plan-response
jsonld:
- class_count: 7
  name: Hackshop Dev Context
  property_count: 44
  slug: hackshop-dev-context
layout: provider
modified: '2026-11-10'
name: Hackshop
nav: Providers
network: true
overview: 'Hackshop publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Plan API. Tagged areas include Open Source, Artificial Intelligence, Hardware, Gadgets, and Community.


  The Hackshop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Hackshop API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: hackshop-dev-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hackshop-dev/hackshop-dev-2026-12-08T213722.png
security:
- kind: domain-security
  name: Hackshop Domain Security
  slug: hackshop-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hackshop-dev
tags:
- Open Source
- Artificial Intelligence
- Hardware
- Gadgets
- Community
website: https://hackshop.dev/
---
