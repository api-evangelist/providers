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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Parahuman provides an AI‑powered social listening platform with an MCP server at https://api.parahuman.co/mcp/v1 (requires OAuth).
  name: Parahuman API
  slug: parahuman-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/parahuman-co/plans/parahuman-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parahuman-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/parahuman-co/llms/parahuman-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parahuman-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/parahuman-co/well-known/parahuman-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parahuman-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/parahuman-co/hosts/parahuman-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parahuman-co-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parahuman.co/terms
- group: operate
  title: ''
  type: Support
  url: https://parahuman.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parahuman.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://parahuman.co/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://parahuman.co/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://parahuman.co/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parahuman
- group: auth
  href: https://artifacts.apis.io/parahuman-co/security/parahuman-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parahuman-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parahuman.co/
coverage:
  checked: '2026-11-20'
  detail: MCP server requires OAuth login, no public OpenAPI spec available.
  evidence:
  - status: 401
    url: https://api.parahuman.co/mcp/v1
  reason: auth-required
  state: gated
created: '2026-11-20'
description: Parahuman provides an AI‑powered social listening platform that monitors brand mentions across LinkedIn, X, Reddit, Bluesky and other social channels. It uses natural‑language processing to surface relevant posts, tag them by intent such as buy interest or bug reports, and delivers alerts via email, Slack or webhooks. The service offers a free trial with 5,000 mentions and tiered pricing for larger teams, aiming to help modern brands stay ahead of conversations and respond quickly.
image: https://parahuman.co/opengraph-image.png?opengraph-image.13mw8ymgbxsvq.png
layout: provider
modified: '2026-11-20'
name: Parahuman
nav: Providers
network: true
overview: 'Parahuman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Listening, Brand Monitoring, Software-as-a-Service, and Marketing.


  Parahuman''s developer surface includes support, pricing, documentation, changelog, and 9 more developer resources.'
plans:
- name: Parahuman Plans Pricing
  plan_count: 4
  slug: parahuman-co-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parahuman Domain Security
  slug: parahuman-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: parahuman-co
tags:
- Artificial Intelligence
- Social Listening
- Brand Monitoring
- Software-as-a-Service
- Marketing
website: https://parahuman.co/
---
