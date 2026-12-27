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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides MCP-native validation for AI agents. Pricing details are listed on the pricing page.
  name: Sunaiva Core API
  slug: sunaiva-core-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sunaivacore-io/plans/sunaivacore-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunaivacore-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sunaivacore-io/security/sunaivacore-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sunaivacore-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sunaivacore-io/llms/sunaivacore-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunaivacore-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/sunaivacore-io/well-known/sunaivacore-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sunaivacore-io-security.txt
- group: agent
  href: https://artifacts.apis.io/sunaivacore-io/well-known/sunaivacore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunaivacore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunaivacore-io/hosts/sunaivacore-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sunaivacore-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunaivacore-io/vendors/sunaivacore-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sunaivacore-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://sunaivacore.io/pricing.html
- group: auth
  href: https://artifacts.apis.io/sunaivacore-io/security/sunaivacore-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sunaivacore-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sunaivacore-io/security/sunaivacore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunaivacore-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunaivacore.io/
coverage:
  checked: '2026-11-25'
  detail: Pricing page provides API information but no machine-readable specification is available.
  evidence:
  - status: 200
    url: https://sunaivacore.io/pricing.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sunaiva Core provides MCP-native runtime validation for AI agents, offering the Sunaiva Gate product that intercepts and validates every agent action against a set of rules. It supplies a patent‑pending Triple‑Gate architecture for conjunctive AND‑logic enforcement, cryptographic proof, and pre‑deploy audit, available in free and paid tiers for individual developers and teams building AI coding agents.
image: https://sunaivacore.io/assets/og-image.png
layout: provider
modified: '2026-11-25'
name: Sunaiva Core
nav: Providers
network: true
overview: 'Sunaiva Core is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Validation, MCP-Native, Compliance, and Audit.


  Sunaiva Core''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Sunaiva Core Plans Pricing
  plan_count: 3
  slug: sunaivacore-io-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sunaiva Core Domain Security
  slug: sunaivacore-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Sunaiva Core Vulnerability Disclosure
  slug: sunaivacore-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sunaivacore-io
tags:
- AI Validation
- MCP-Native
- Compliance
- Audit
website: https://sunaivacore.io/
---
