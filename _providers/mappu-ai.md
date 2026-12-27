---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mappu Agentic Access
  operation_count: 7
  slug: mappu-ai-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://www.mappu.ai
  baseurl_source: declared
  description: The Agent Content API from Mappu — 7 operation(s) for agent content.
  name: Mappu Agent Content API
  slug: mappu-ai-agent-content-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/mappu-ai/agentic-access/mappu-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mappu-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mappu-ai/plans/mappu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mappu-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mappu-ai/rules/mappu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mappu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mappu-ai/json-ld/mappu-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mappu-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mappu-ai/vocabulary/mappu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mappu-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mappu-ai/data-model/mappu-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mappu-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mappu-ai/security/mappu-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mappu-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mappu-ai/errors/mappu-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mappu-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mappu-ai/conformance/mappu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mappu-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mappu-ai/llms/mappu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mappu-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/mappu-ai/well-known/mappu-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mappu-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/mappu-ai/well-known/mappu-ai-mappu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mappu-ai-mappu-security.txt
- group: agent
  href: https://artifacts.apis.io/mappu-ai/well-known/mappu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mappu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mappu-ai/hosts/mappu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mappu-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mappu-ai/vendors/mappu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mappu-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mappu.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mappu.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mappu.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.mappu.ai/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.mappu.ai/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.mappu.ai/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/mappu-ai/security/mappu-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mappu-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mappu-ai/security/mappu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mappu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mappu.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mappu.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.mappu.ai/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Mappu is an AI-powered trip planning and live audio guide platform that lets users create itineraries on a map and walk with narrated audio guides. It offers free audio guides, AI chat assistance, and credit‑based premium features for deeper itinerary customization. The service integrates OpenStreetMap data and supports multiple languages, targeting travelers seeking personalized, on‑the‑go travel experiences.
image: https://www.mappu.ai/og.png
json_schemas:
- name: Catalog
  property_count: 3
  slug: mappu-ai-catalog
jsonld:
- class_count: 2
  name: Mappu Ai Context
  property_count: 10
  slug: mappu-ai-context
layout: provider
modified: '2026-11-17'
name: Mappu
nav: Providers
network: true
overview: 'Mappu publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent Content API. Tagged areas include Travel, Artificial Intelligence, Audio Guide, Mapping, and Mobile App.


  The Mappu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mappu''s developer surface includes pricing, documentation, API reference, and 23 more developer resources.'
plans:
- name: Mappu Plans Pricing
  plan_count: 4
  slug: mappu-ai-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Mappu API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: mappu-ai-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 41.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 22.6
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mappu-ai/mappu-ai-2026-12-08T230050.png
security:
- kind: domain-security
  name: Mappu Domain Security
  slug: mappu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mappu Vulnerability Disclosure
  slug: mappu-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mappu-ai
tags:
- Travel
- Artificial Intelligence
- Audio Guide
- Mapping
- Mobile App
website: https://mappu.ai/
---
