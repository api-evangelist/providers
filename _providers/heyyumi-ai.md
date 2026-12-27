---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Heyyumi AI Agentic Access
  operation_count: 13
  slug: heyyumi-ai-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Categories API from Heyyumi AI — 1 operation(s) for categories.
  name: Heyyumi AI Categories API
  slug: heyyumi-ai-categories-api
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Live Status API from Heyyumi AI — 2 operation(s) for live status.
  name: Heyyumi AI Live Status API
  slug: heyyumi-ai-live-status-api
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Meta API from Heyyumi AI — 1 operation(s) for meta.
  name: Heyyumi AI Meta API
  slug: heyyumi-ai-meta-api
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Places API from Heyyumi AI — 4 operation(s) for places.
  name: Heyyumi AI Places API
  slug: heyyumi-ai-places-api
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Regions API from Heyyumi AI — 1 operation(s) for regions.
  name: Heyyumi AI Regions API
  slug: heyyumi-ai-regions-api
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Reservations API from Heyyumi AI — 2 operation(s) for reservations.
  name: Heyyumi AI Reservations API
  slug: heyyumi-ai-reservations-api
- baseURL: https://api.heyyumi.ai
  baseurl_source: declared
  description: The Stats API from Heyyumi AI — 1 operation(s) for stats.
  name: Heyyumi AI Stats API
  slug: heyyumi-ai-stats-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/heyyumi-ai/capabilities/heyyumi-ai-capability-edges.yml
  title: Heyyumi AI Business Capability Map
  type: CapabilityMap
  url: capabilities/heyyumi-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heyyumi-ai/agentic-access/heyyumi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heyyumi-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/heyyumi-ai/plans/heyyumi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heyyumi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heyyumi-ai/rules/heyyumi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/heyyumi-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/heyyumi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heyyumi-ai/conventions/heyyumi-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/heyyumi-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/heyyumi-ai/conventions/heyyumi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heyyumi-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/heyyumi-ai/errors/heyyumi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heyyumi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heyyumi-ai/conformance/heyyumi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heyyumi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heyyumi-ai/llms/heyyumi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyyumi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/heyyumi-ai/well-known/heyyumi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyyumi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyyumi-ai/hosts/heyyumi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyyumi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyyumi-ai/vendors/heyyumi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyyumi-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyyumi.ai/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://heyyumi.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyyumi.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://heyyumi.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://heyyumi.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://heyyumi.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://heyyumi.ai/developers/api-reference
- group: auth
  href: https://artifacts.apis.io/heyyumi-ai/authentication/heyyumi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heyyumi-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/heyyumi-ai/security/heyyumi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyyumi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyyumi.ai/
created: '2026-11-11'
description: 'heyyumi-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://heyyumi.ai/og/heyyumi-home-v2.png
layout: provider
modified: '2026-11-11'
name: Heyyumi AI
nav: Providers
network: true
overview: 'Heyyumi AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Categories API, Live Status API, Meta API, and 4 more. Tagged areas include Company.


  The Heyyumi AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Heyyumi AI''s developer surface includes sandbox, pricing, API reference, authentication, and 19 more developer resources.'
plans:
- name: Heyyumi AI Plans Pricing
  plan_count: 3
  slug: heyyumi-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Heyyumi AI API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: heyyumi-ai-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.56
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 36.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heyyumi-ai/heyyumi-ai-2026-12-08T214536.png
security:
- kind: authentication
  name: Heyyumi AI Authentication
  slug: heyyumi-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Heyyumi AI Domain Security
  slug: heyyumi-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: heyyumi-ai-make-reservation
  slug: heyyumi-ai-make-reservation
  url: https://artifacts.apis.io/heyyumi-ai/skills/heyyumi-ai-make-reservation.md
slug: heyyumi-ai
tags:
- Company
website: https://heyyumi.ai/
---
