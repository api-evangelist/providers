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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/epicured/llms/epicured-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epicured-llms.txt
- group: agent
  href: https://artifacts.apis.io/epicured/well-known/epicured-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epicured-well-known.yml
- group: other
  href: https://artifacts.apis.io/epicured/hosts/epicured-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epicured-hosts.yml
- group: other
  href: https://artifacts.apis.io/epicured/vendors/epicured-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epicured-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epicured.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epicured.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://epicured.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/epicured/security/epicured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epicured-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epicured.com
- group: company
  title: ''
  type: Blog
  url: https://epicured.com/blogs/the-digest
created: '2026-12-01'
description: Epicured provides low‑FODMAP meal delivery services, offering fresh, chef‑crafted meals designed for individuals with specific dietary needs. Their platform allows customers to select meals, manage subscriptions, and receive nutrition‑focused food directly to their door. The company emphasizes health, convenience, and personalized dietary support, catering to those managing IBS, Crohn’s disease, or other digestive sensitivities. Epicured’s mission is to make low‑FODMAP eating simple and enjoyable, backed by nutritionists and culinary experts.
image: http://epicured.com/cdn/shop/files/socialshare.jpg?v=1769019538
layout: provider
modified: '2026-12-01'
name: Epicured
nav: Providers
network: true
overview: 'Epicured is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Meal Delivery, Low FODMAP, and Health.


  Epicured''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.93
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epicured Domain Security
  slug: epicured-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epicured
tags:
- Company
- Food
- Meal Delivery
- Low FODMAP
- Health
website: https://epicured.com
---
