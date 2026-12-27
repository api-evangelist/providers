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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for SupaPark developers, covering endpoints for park data, wait times, and AI planning.
  name: SupaPark API
  slug: supapark-api
- baseURL: https://supapark.com
  baseurl_source: declared
  description: SupaPark API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SupaPark API
  slug: supapark-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/supapark-com/capabilities/supapark-com-capability-edges.yml
  title: SupaPark Business Capability Map
  type: CapabilityMap
  url: capabilities/supapark-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/supapark-com/plans/supapark-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supapark-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supapark-com/rules/supapark-com-rules.yml
  title: ''
  type: Spectral
  url: rules/supapark-com-rules.yml
- group: design
  href: https://artifacts.apis.io/supapark-com/json-ld/supapark-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supapark-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/supapark-com/vocabulary/supapark-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supapark-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/supapark-com/data-model/supapark-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supapark-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/supapark-com/conformance/supapark-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supapark-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supapark-com/llms/supapark-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supapark-com-llms.txt
- group: other
  href: https://artifacts.apis.io/supapark-com/a2a/supapark-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/supapark-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/supapark-com/well-known/supapark-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supapark-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supapark-com/hosts/supapark-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supapark-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/supapark-com/vendors/supapark-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supapark-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supapark.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://supapark.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supapark.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://supapark.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://supapark.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://supapark.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://supapark.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://supapark.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/supapark-com/security/supapark-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supapark-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supapark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://supapark.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://supapark.com/pricing
coverage:
  checked: '2026-11-26'
  detail: API endpoints require authentication and return 401 for OpenAPI and GraphQL discovery.
  evidence:
  - status: 404
    url: https://api.supapark.com/openapi.json
  - status: 401
    url: https://api.supapark.com/graphql
  reason: auth-required
  state: gated
created: '2026-11-26'
description: SupaPark is an independent Disney park planning service for Walt Disney World and Disneyland Resort, offering live wait times, crowd forecasts, Lightning Lane and dining alerts, and an AI planner named Merlin. It provides web and mobile apps for iOS and Android, and is not affiliated with Disney.
image: https://supapark.com/brand/social-square-1080.jpg
json_schemas:
- name: PostApiAgentToolsGetLightningLaneSelloutsRequest
  property_count: 2
  slug: supapark-com-post-api-agent-tools-get-lightning-lane-sellouts-request
jsonld:
- class_count: 1
  name: Supapark Com Context
  property_count: 2
  slug: supapark-com-context
layout: provider
modified: '2026-11-26'
name: SupaPark
nav: Providers
network: true
overview: 'SupaPark is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Entertainment, Mobile App, and Disney.


  The SupaPark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SupaPark''s developer surface includes support, changelog, engineering blog, API reference, documentation, pricing, and 18 more developer resources.'
plans:
- name: SupaPark Plans Pricing
  plan_count: 6
  slug: supapark-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SupaPark API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: supapark-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 34.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 35.3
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SupaPark Domain Security
  slug: supapark-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: supapark-com
tags:
- Company
- Travel
- Entertainment
- Mobile App
- Disney
website: https://supapark.com/
---
