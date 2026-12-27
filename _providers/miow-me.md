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
    agent_card: conformant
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
    error_semantics: derived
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
  score: 8.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: miow Agentic Access
  operation_count: 6
  slug: miow-me-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- description: Miow platform API providing access to site content, llms, search and MCP endpoints.
  name: miow API
  slug: miow-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/miow-me/agentic-access/miow-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/miow-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/miow-me/plans/miow-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/miow-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/miow-me/rules/miow-me-rules.yml
  title: ''
  type: Spectral
  url: rules/miow-me-rules.yml
- group: design
  href: https://artifacts.apis.io/miow-me/errors/miow-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/miow-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/miow-me/conformance/miow-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/miow-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/miow-me/llms/miow-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miow-me-llms.txt
- group: other
  href: https://artifacts.apis.io/miow-me/a2a/miow-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/miow-me-a2a.yml
- group: other
  href: https://artifacts.apis.io/miow-me/hosts/miow-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/miow-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/miow-me/vendors/miow-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/miow-me-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://miow.me/docs/start
- group: auth
  href: https://artifacts.apis.io/miow-me/security/miow-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miow-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://miow.me/
- group: docs
  title: ''
  type: Documentation
  url: https://miow.me/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://miow.me/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://miow.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://miow.me/privacy
created: '2026-11-18'
description: Miow Ltd operates miow.me, a platform that helps small businesses build, host, and manage websites using AI‑assisted tools. Users can start from sample sites, import existing sites, customize content via a mobile-friendly editor, and publish under their own domains. The service offers a 14‑day free trial followed by subscription plans, integrates with Stripe for payments, and provides features such as AI agents, wikis, and video guides. Miow emphasizes privacy, security, and compliance with UK regulations, and its team is based in London.
image: https://miow.me/og.png?v=mweyhy72
layout: provider
modified: '2026-11-18'
name: miow
nav: Providers
network: true
overview: 'miow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Website Builder, Small Business, AI Tools, Subscription, and United Kingdom.


  The miow catalog on APIs.io includes 1 Spectral governance ruleset.


  miow''s developer surface includes getting-started guide, documentation, pricing, and 13 more developer resources.'
plans:
- name: miow Plans Pricing
  plan_count: 3
  slug: miow-me-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: miow API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: miow-me-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 23.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: miow Domain Security
  slug: miow-me-domain-security
  summary_line: TLSv1.3 · HSTS
slug: miow-me
tags:
- Website Builder
- Small Business
- AI Tools
- Subscription
- United Kingdom
website: https://miow.me/
---
