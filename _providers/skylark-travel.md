---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/skylark-travel/rate-limits/skylark-travel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skylark-travel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skylark-travel/plans/skylark-travel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skylark-travel-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/skylark-travel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skylark-travel/conventions/skylark-travel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skylark-travel-conventions.yml
- group: design
  href: https://artifacts.apis.io/skylark-travel/conformance/skylark-travel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skylark-travel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skylark-travel/llms/skylark-travel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skylark-travel-llms.txt
- group: agent
  href: https://artifacts.apis.io/skylark-travel/well-known/skylark-travel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skylark-travel-well-known.yml
- group: other
  href: https://artifacts.apis.io/skylark-travel/hosts/skylark-travel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skylark-travel-hosts.yml
- group: other
  href: https://artifacts.apis.io/skylark-travel/vendors/skylark-travel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skylark-travel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skylark-travel/security/skylark-travel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skylark-travel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skylark.com
- group: company
  title: ''
  type: About
  url: https://skylark.com/about/company
- group: docs
  title: ''
  type: Guides
  url: https://skylark.com/guides
- group: company
  title: ''
  type: Newsroom
  url: https://skylark.com/press
- group: start
  title: ''
  type: Login
  url: https://app.skylark.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skylark.com/about/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skylark.com/about/terms
created: '2026-12-21'
description: SKYLARK (legal entity Skylark Travel Group, Inc.) is a tech-forward luxury travel agency and hotel booking membership, booking luxury stays since 2014. Its site combines online booking with human travel advisors and an AI chat assistant (Sky), offering member rates and VIP perks such as daily breakfast, property credits and priority room upgrades at a curated collection of hand-picked luxury hotels, with a paid SKYLARK Friend membership tier.
image: https://d3fwpicywc9t89.cloudfront.net/public/images/favicons/skylark-bird-192.png
layout: provider
modified: '2026-12-24'
name: Skylark
nav: Providers
network: true
overview: Skylark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hotels, Luxury Travel, and Hotel Booking.
plans:
- name: Skylark Plans Pricing
  plan_count: 2
  slug: skylark-travel-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Skylark Rate Limits
  slug: skylark-travel-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skylark Domain Security
  slug: skylark-travel-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: skylark
  slug: skylark-travel-official-skill
  url: https://artifacts.apis.io/skylark-travel/skills/skylark-travel-official-skill.md
slug: skylark-travel
tags:
- Company
- Travel
- Hotels
- Luxury Travel
- Hotel Booking
- Travel Agency
- Membership
website: https://skylark.com
---
