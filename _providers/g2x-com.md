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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WebMCP read transport API for G2X procurement intelligence.
  name: G2X WebMCP
  slug: g2x-webmcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/g2x-com/plans/g2x-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/g2x-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/g2x-com/cli/g2x-com-cli.yml
  title: ''
  type: CLI
  url: cli/g2x-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/g2x-com/authentication/g2x-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/g2x-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/g2x-com/conformance/g2x-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/g2x-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/g2x-com/llms/g2x-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/g2x-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/g2x-com/well-known/g2x-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/g2x-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/g2x-com/hosts/g2x-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g2x-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/g2x-com/vendors/g2x-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g2x-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://g2x.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://g2x.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://g2x.com/docs
- group: company
  title: ''
  type: Blog
  url: https://g2x.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://g2x.com/sign-up/free
- group: commercial
  title: ''
  type: Pricing
  url: https://g2x.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://g2x.com/developer
- group: auth
  href: https://artifacts.apis.io/g2x-com/security/g2x-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g2x-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://g2x.com/
created: '2026-11-09'
description: G2X provides an intelligence and execution platform for government‑contracting (GovCon) teams. The platform aggregates federal, state and local procurement data, offers market‑intelligence alerts, bid/no‑bid scoring, pipeline tracking and integrates AI agents for research, capture and proposal work. It is sold to GovCon growth teams and agencies that need a unified workspace for opportunity discovery and bid management.
image: https://g2x.com/social/card/site/home?v=1b6aaca7b2d3
layout: provider
modified: '2026-11-09'
name: g2x-com
nav: Providers
network: true
overview: 'g2x-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GovCon, Market Intelligence, Bid Management, Pipeline Management, and AI Platform.


  g2x-com''s developer surface includes CLI, authentication, support, documentation, engineering blog, signup flow, pricing, and 10 more developer resources.'
plans:
- name: g2x-com Plans Pricing
  plan_count: 5
  slug: g2x-com-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 28.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/g2x-com/g2x-com-2026-12-08T211224.png
security:
- kind: authentication
  name: g2x-com Authentication
  slug: g2x-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: g2x-com Domain Security
  slug: g2x-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: g2x-com
tags:
- GovCon
- Market Intelligence
- Bid Management
- Pipeline Management
- AI Platform
- Procurement
website: https://g2x.com/
---
