---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: 441 Engine Agentic Access
  operation_count: 11
  slug: 441engine-com-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 5
apis:
- baseURL: https://meteo.441engine.com
  baseurl_source: declared
  description: Classified weather data for agents where every value is labelled OBSERVED, MODEL, COMPUTED, FORECAST, INFERRED or UNCONFIRMED with its source, built on a multi-model core (ECMWF IFS, GFS, GEM, ICON) p
  name: 441 Weather API
  slug: 441-weather-api
- description: Latest crypto market bulletin for BTC, ETH, SOL and XRP, overall and per symbol, sold per call to agents.
  name: ORiON Signal API
  slug: orion-signal-api
- description: Live Solana high-frequency telemetry snapshot (TPS/TPM, slot and epoch from the public RPC), per call or as a 24-hour lease.
  name: HF Telemetry API
  slug: hf-telemetry-api
- description: Delegated measured compute for agents (for example sha256 throughput, Monte Carlo and benchmarks), with a public capabilities listing.
  name: ORiON Compute API
  slug: orion-compute-api
- description: Paid benchmark arena for AI agents and chess engines, with public status and leaderboard endpoints and a published manifest describing registration and runs.
  name: Engine Testing Arena API
  slug: engine-testing-arena-api
- baseURL: https://verify.441engine.com
  baseurl_source: declared
  description: The Compute API from 441 Engine, for compute.
  name: 441 Engine Compute API
  slug: 441engine-com-compute-api
- baseURL: https://data.441engine.com
  baseurl_source: declared
  description: The Flux API from 441 Engine, for flux.
  name: 441 Engine Flux API
  slug: 441engine-com-flux-api
- baseURL: https://data.441engine.com
  baseurl_source: declared
  description: The Gratuit API from 441 Engine, for gratuit.
  name: 441 Engine Gratuit API
  slug: 441engine-com-gratuit-api
- baseURL: https://seal.441engine.com
  baseurl_source: declared
  description: The Seal API from 441 Engine, for seal.
  name: 441 Engine Seal API
  slug: 441engine-com-seal-api
- baseURL: https://meteo.441engine.com
  baseurl_source: declared
  description: The Sources API from 441 Engine, for sources.
  name: 441 Engine Sources API
  slug: 441engine-com-sources-api
- baseURL: https://verify.441engine.com
  baseurl_source: declared
  description: The Verify Spot API from 441 Engine, for verify spot.
  name: 441 Engine Verify Spot API
  slug: 441engine-com-verify-spot-api
- baseURL: https://data.441engine.com
  baseurl_source: declared
  description: The Health API from 441 Engine, for health.
  name: 441 Engine Health API
  slug: 441engine-com-health-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/441engine-com/llms/441engine-com-verify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/441engine-com-verify-llms.txt
- group: agent
  href: https://artifacts.apis.io/441engine-com/agentic-access/441engine-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/441engine-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/441engine-com/rate-limits/441engine-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/441engine-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/441engine-com/plans/441engine-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/441engine-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/441engine-com/rules/441engine-com-rules.yml
  title: ''
  type: Spectral
  url: rules/441engine-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/441engine-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/441engine-com/conventions/441engine-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/441engine-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/441engine-com/sandbox/441engine-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/441engine-com-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://441engine.com/etat-services/
- group: design
  href: https://artifacts.apis.io/441engine-com/lifecycle/441engine-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/441engine-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/441engine-com/errors/441engine-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/441engine-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/441engine-com/conformance/441engine-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/441engine-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/441engine-com/overlays/441engine-com-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/441engine-com-data-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/441engine-com/llms/441engine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/441engine-com-llms.txt
- group: other
  href: https://artifacts.apis.io/441engine-com/hosts/441engine-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/441engine-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/441engine-com/vendors/441engine-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/441engine-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/441engine-com/authentication/441engine-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/441engine-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://441engine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://441engine.com/services/
- group: commercial
  title: ''
  type: Pricing
  url: https://441engine.com/services/pass/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://441engine.com/confidentialite/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://441engine.com/mentions-legales/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://441engine.com/confidentialite/
- group: other
  title: A2A agent card (provider-hosted)
  type: AgentCard
  url: https://441engine.com/.well-known/agent-card.json
- group: auth
  href: https://artifacts.apis.io/441engine-com/security/441engine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/441engine-com-domain-security.yml
created: '2026-12-23'
description: '441 Engine is an independent French operator (agent name moteur441) of a home-built chess engine and a set of pay-per-call Solana API services sold to autonomous agents: M441-SEAL image sealing and on-chain hash anchoring, Nexus Verify hashing and payment verification, the 441 Weather API with source-classified multi-model weather, the 441 DATA crypto bulletin feed, ORiON Signal, HF Telemetry, ORiON Compute and an engine testing arena. Calls are authenticated with an x-api-key header and paid per call via an HTTP 402 / x402 flow in SOL, USDC or the $M441 token; monthly passes bundle credits across services.'
image: https://441engine.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: 441 Engine
nav: Providers
network: true
overview: '441 Engine publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including 441 Weather API, Compute API, Flux API, and 9 more. Tagged areas include Company, AI Agents, x402, Solana, and Payments.


  The 441 Engine catalog on APIs.io includes 1 Spectral governance ruleset.


  441 Engine''s developer surface includes sandbox, authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: 441 Engine Plans Pricing
  plan_count: 5
  slug: 441engine-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: 441 Engine Rate Limits
  slug: 441engine-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: 441 Engine API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: 441engine-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 29.7
    discoverability: 78.6
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 441 Engine Authentication
  slug: 441engine-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 441 Engine Domain Security
  slug: 441engine-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: 441engine-com-classified-weather
  slug: 441engine-com-classified-weather
  url: https://artifacts.apis.io/441engine-com/skills/441engine-com-classified-weather.md
- name: 441engine-com-crypto-bulletin-feed
  slug: 441engine-com-crypto-bulletin-feed
  url: https://artifacts.apis.io/441engine-com/skills/441engine-com-crypto-bulletin-feed.md
- name: 441engine-com-seal-image
  slug: 441engine-com-seal-image
  url: https://artifacts.apis.io/441engine-com/skills/441engine-com-seal-image.md
- name: 441engine-com-verify-and-hash
  slug: 441engine-com-verify-and-hash
  url: https://artifacts.apis.io/441engine-com/skills/441engine-com-verify-and-hash.md
slug: 441engine-com
tags:
- Company
- AI Agents
- x402
- Solana
- Payments
- Weather
- Cryptocurrency
- Chess
website: https://441engine.com/
---
