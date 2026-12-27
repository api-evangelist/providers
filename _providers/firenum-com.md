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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: firenum Agentic Access
  operation_count: 1
  slug: firenum-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://firenum.com
  baseurl_source: declared
  description: The Fire Plan API from firenum — 1 operation(s) for fire plan.
  name: firenum Fire Plan API
  slug: firenum-com-fire-plan-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/firenum-com/capabilities/firenum-com-capability-edges.yml
  title: firenum Business Capability Map
  type: CapabilityMap
  url: capabilities/firenum-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firenum-com/agentic-access/firenum-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firenum-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/firenum-com/plans/firenum-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firenum-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firenum-com/rules/firenum-com-rules.yml
  title: ''
  type: Spectral
  url: rules/firenum-com-rules.yml
- group: design
  href: https://artifacts.apis.io/firenum-com/errors/firenum-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firenum-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firenum-com/conformance/firenum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firenum-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firenum-com/llms/firenum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firenum-com-llms.txt
- group: other
  href: https://artifacts.apis.io/firenum-com/a2a/firenum-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/firenum-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/firenum-com/well-known/firenum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firenum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/firenum-com/hosts/firenum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firenum-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/firenum-com/vendors/firenum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firenum-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firenum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firenum.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://firenum.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://firenum.com/guides
- group: company
  title: ''
  type: Blog
  url: https://firenum.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://firenum.com/developers
- group: auth
  href: https://artifacts.apis.io/firenum-com/security/firenum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firenum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firenum.com/
created: '2026-11-08'
description: firenum LLC provides a free retirement planner and FIRE calculators, built with input from a CFP® professional and fee‑only financial advisors. The tool helps users estimate retirement dates, assess whether savings will last, and explore scenarios with US taxes, Social Security, and market assumptions dating back to 1872. It offers a no‑sign‑up, ad‑free experience, focusing on transparent, user‑friendly financial planning for individuals and couples.
image: https://firenum.com/og-image.png
layout: provider
modified: '2026-11-08'
name: firenum
nav: Providers
network: true
overview: 'firenum publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Fire Plan API. Tagged areas include Finance, Retirement, Calculator, Free, and Personal Finance.


  The firenum catalog on APIs.io includes 1 Spectral governance ruleset.


  firenum''s developer surface includes documentation, engineering blog, API reference, and 16 more developer resources.'
plans:
- name: firenum Plans Pricing
  plan_count: 2
  slug: firenum-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: firenum API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: firenum-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 18.6
    discoverability: 85.7
    operational_transparency: 0.0
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: firenum Domain Security
  slug: firenum-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firenum-com
tags:
- Finance
- Retirement
- Calculator
- Free
- Personal Finance
website: https://firenum.com/
---
