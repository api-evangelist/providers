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
  dimensions:
    agent_card: false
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
    idempotency: verified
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
    pagination_ratio: false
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TrustBench Agentic Access
  operation_count: 7
  slug: trustbench-io-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://trustbench.io
  baseurl_source: declared
  description: Public, immutable Routing Receipt envelopes addressable by ULID. No auth required.
  name: TrustBench Receipts API
  slug: trustbench-io-receipts-api
- baseURL: https://trustbench.io
  baseurl_source: declared
  description: Paid endpoints that produce a Routing Decision plus an Ed25519-signed Routing Receipt.
  name: TrustBench Routing API
  slug: trustbench-io-routing-api
- baseURL: https://trustbench.io
  baseurl_source: declared
  description: Public liveness telemetry and pricing surfaces. HTML by default; JSON via content negotiation.
  name: TrustBench Telemetry API
  slug: trustbench-io-telemetry-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/trustbench-io/capabilities/trustbench-io-capability-edges.yml
  title: TrustBench Business Capability Map
  type: CapabilityMap
  url: capabilities/trustbench-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trustbench-io/agentic-access/trustbench-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustbench-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trustbench-io/plans/trustbench-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustbench-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trustbench-io/rules/trustbench-io-rules.yml
  title: ''
  type: Spectral
  url: rules/trustbench-io-rules.yml
- group: design
  href: https://artifacts.apis.io/trustbench-io/vocabulary/trustbench-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustbench-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trustbench-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trustbench-io/conventions/trustbench-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trustbench-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustbench-io/conventions/trustbench-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustbench-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustbench-io/errors/trustbench-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustbench-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustbench-io/conformance/trustbench-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustbench-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustbench-io/llms/trustbench-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustbench-io-llms.txt
- group: other
  href: https://artifacts.apis.io/trustbench-io/hosts/trustbench-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustbench-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustbench-io/vendors/trustbench-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustbench-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trustbench-io/authentication/trustbench-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustbench-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trustbench-io/security/trustbench-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustbench-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustbench.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://trustbench.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustbench.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustbench.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://trustbench.io/skill.md
created: '2026-11-27'
description: TrustBench provides a cross‑network registry and live telemetry for x402‑style payment endpoints. It offers a non‑custodial smart router that aggregates rankings, methodology, pricing, and analytics for agent payments across multiple blockchains. The platform signs receipts with Ed25519, enforces fail‑safe paywalls and spend caps, and supplies real‑time latency and uptime metrics, all publicly accessible via its website and well‑known endpoints.
image: https://trustbench.io/og/home.png
layout: provider
modified: '2026-11-27'
name: TrustBench
nav: Providers
network: true
overview: 'TrustBench publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Receipts API, Routing API, and Telemetry API. Tagged areas include Fintech, Payments, Blockchain, Registry, and Telemetry.


  The TrustBench catalog on APIs.io includes 1 Spectral governance ruleset.


  TrustBench''s developer surface includes authentication, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: TrustBench Plans Pricing
  plan_count: 7
  slug: trustbench-io-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TrustBench API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: trustbench-io-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TrustBench Authentication
  slug: trustbench-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TrustBench Domain Security
  slug: trustbench-io-domain-security
  summary_line: TLSv1.3
slug: trustbench-io
tags:
- Fintech
- Payments
- Blockchain
- Registry
- Telemetry
website: https://trustbench.io/
---
