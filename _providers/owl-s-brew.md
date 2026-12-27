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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to Owl's Brew data.
  name: Owl's Brew GraphQL API
  slug: owls-brew-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/owl-s-brew/llms/owl-s-brew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owl-s-brew-llms.txt
- group: agent
  href: https://artifacts.apis.io/owl-s-brew/well-known/owl-s-brew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owl-s-brew-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drinkwiseco.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drinkwiseco.com/policies/privacy-policy
- group: other
  href: https://artifacts.apis.io/owl-s-brew/hosts/owl-s-brew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/owl-s-brew-hosts.yml
- group: other
  href: https://artifacts.apis.io/owl-s-brew/vendors/owl-s-brew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/owl-s-brew-vendors.yml
- group: auth
  href: https://artifacts.apis.io/owl-s-brew/security/owl-s-brew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owl-s-brew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theowlsbrew.com
coverage:
  checked: '2026-12-18'
  detail: OWLSBREW provides beverage services and does not expose a software API.
  evidence:
  - status: 200
    url: https://owlsbrew.com/
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: 'Owl''s Brew is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.drinkwiseco.com/cdn/shop/files/Spiked-Pop-Cream-Soda-Pouring.jpg?v=1794750658
layout: provider
modified: '2026-12-18'
name: Owl's Brew
nav: Providers
network: true
overview: Owl's Brew is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hard Soda, Vodka Lemonade, Spirits, Non‑Alcoholic Mixers, and Plant Powered.
random_paper: 15
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Owl's Brew Domain Security
  slug: owl-s-brew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: owl-s-brew
tags:
- Hard Soda
- Vodka Lemonade
- Spirits
- Non‑Alcoholic Mixers
- Plant Powered
website: https://www.theowlsbrew.com
---
