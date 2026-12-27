---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: TariffMonkee Agentic Access
  operation_count: 39
  slug: tariffmonkee-com-agentic-access
  summary_line: 39 operations · 11 acting
api_count: 1
apis:
- baseURL: https://tariffmonkee.com
  baseurl_source: declared
  description: The Paid API from TariffMonkee, for paid.
  name: TariffMonkee Paid API
  slug: tariffmonkee-com-paid-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/tariffmonkee-com/capabilities/tariffmonkee-com-capability-edges.yml
  title: TariffMonkee Business Capability Map
  type: CapabilityMap
  url: capabilities/tariffmonkee-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tariffmonkee-com/agentic-access/tariffmonkee-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tariffmonkee-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tariffmonkee-com/plans/tariffmonkee-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tariffmonkee-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tariffmonkee-com/rules/tariffmonkee-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tariffmonkee-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tariffmonkee-com/errors/tariffmonkee-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tariffmonkee-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tariffmonkee-com/conformance/tariffmonkee-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tariffmonkee-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tariffmonkee-com/llms/tariffmonkee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tariffmonkee-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tariffmonkee-com/a2a/tariffmonkee-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tariffmonkee-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tariffmonkee-com/well-known/tariffmonkee-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tariffmonkee-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tariffmonkee-com/hosts/tariffmonkee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tariffmonkee-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tariffmonkee-com/vendors/tariffmonkee-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tariffmonkee-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tariffmonkee.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tariffmonkee.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tariffmonkee.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://tariffmonkee.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tariffmonkee.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TariffMonkee
- group: auth
  href: https://artifacts.apis.io/tariffmonkee-com/security/tariffmonkee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tariffmonkee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tariffmonkee.com/
created: '2026-11-26'
description: TariffMonkee provides small, single‑purpose web data APIs that AI agents can call on a per‑call basis using USDC via the x402 protocol. The platform offers a catalog of 39 endpoints covering various data needs, with no accounts, API keys, or subscriptions required. Founded by cybersecurity professional Jeff Anderson, TariffMonkee aims to simplify data access for autonomous agents while ensuring secure, pay‑per‑use transactions.
image: https://tariffmonkee.com/assets/og-image.png
layout: provider
modified: '2026-11-26'
name: TariffMonkee
nav: Providers
network: true
overview: 'TariffMonkee publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Paid API. Tagged areas include AI Agents, Pay-per-call, Web Data, and x402 protocol.


  The TariffMonkee catalog on APIs.io includes 1 Spectral governance ruleset.


  TariffMonkee''s developer surface includes pricing, documentation, API reference, and 16 more developer resources.'
plans:
- name: TariffMonkee Plans Pricing
  plan_count: 39
  slug: tariffmonkee-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: TariffMonkee API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: tariffmonkee-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 36.8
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TariffMonkee Domain Security
  slug: tariffmonkee-com-domain-security
  summary_line: TLSv1.3
slug: tariffmonkee-com
tags:
- AI Agents
- Pay-per-call
- Web Data
- x402 protocol
website: https://tariffmonkee.com/
---
