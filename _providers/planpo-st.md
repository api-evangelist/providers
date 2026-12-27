---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/planpo-st/well-known/planpo-st-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planpo-st-well-known.yml
- group: other
  href: https://artifacts.apis.io/planpo-st/hosts/planpo-st-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planpo-st-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planpo.st/terms
- group: operate
  title: ''
  type: Support
  url: https://planpo.st/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planpo.st/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://planpo.st/pricing
- group: start
  title: ''
  type: Login
  url: https://planpo.st/login
- group: company
  title: ''
  type: Blog
  url: https://planpo.st/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://planpo.st/docs/agents/claude-code
- group: auth
  href: https://artifacts.apis.io/planpo-st/security/planpo-st-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planpo-st-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planpo.st/
- group: docs
  title: ''
  type: Documentation
  url: https://planpo.st/docs/api
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://planpo.st/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: PlanPost provides a platform that enables users to schedule and automate social media posts across multiple networks. The service integrates with popular e‑commerce and subscription platforms such as Stripe, Shopify, and RevenueCat to match revenue data back to each published post. It offers tools for planning, posting, and tracking performance, helping creators and businesses streamline their content distribution workflow.
image: https://planpo.st/opengraph-image
layout: provider
modified: '2026-12-20'
name: PlanPost
nav: Providers
network: true
overview: 'PlanPost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  PlanPost''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 16.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlanPost Domain Security
  slug: planpo-st-domain-security
  summary_line: DMARC
slug: planpo-st
tags:
- Company
website: https://planpo.st/
---
