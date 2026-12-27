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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/turtlenoir-com/plans/turtlenoir-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turtlenoir-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/turtlenoir-com/llms/turtlenoir-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turtlenoir-com-llms.txt
- group: other
  href: https://artifacts.apis.io/turtlenoir-com/hosts/turtlenoir-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turtlenoir-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/turtlenoir-com/vendors/turtlenoir-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turtlenoir-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turtlenoir.com/terms
- group: operate
  title: ''
  type: Support
  url: https://turtlenoir.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turtlenoir.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://turtlenoir.com/blog
- group: auth
  href: https://artifacts.apis.io/turtlenoir-com/security/turtlenoir-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turtlenoir-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turtlenoir.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://turtlenoir.com/mcp
  - status: 200
    url: https://turtlenoir.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Turtle Noir offers an AI‑hosted mystery game where players solve murder‑mystery and lateral‑thinking puzzles through yes/no questions. The platform provides an interactive online experience with AI‑driven storytelling, multiple difficulty levels, and a subscription pricing model. It targets puzzle enthusiasts and casual gamers looking for immersive, narrative‑driven challenges.
image: https://turtlenoir.com/og/og-default-en.png
layout: provider
modified: '2026-11-27'
name: Turtle Noir
nav: Providers
network: true
overview: 'Turtle Noir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Artificial Intelligence, Puzzle, Entertainment, and Online.


  Turtle Noir''s developer surface includes support, engineering blog, and 8 more developer resources.'
plans:
- name: Turtle Noir Plans Pricing
  plan_count: 3
  slug: turtlenoir-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turtle Noir Domain Security
  slug: turtlenoir-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turtlenoir-com
tags:
- Gaming
- Artificial Intelligence
- Puzzle
- Entertainment
- Online
website: https://turtlenoir.com/
---
