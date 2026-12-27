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
  href: https://artifacts.apis.io/dogseechew/llms/dogseechew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dogseechew-llms.txt
- group: agent
  href: https://artifacts.apis.io/dogseechew/well-known/dogseechew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dogseechew-well-known.yml
- group: other
  href: https://artifacts.apis.io/dogseechew/hosts/dogseechew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dogseechew-hosts.yml
- group: other
  href: https://artifacts.apis.io/dogseechew/vendors/dogseechew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dogseechew-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://dogseechew.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/dogseechew/security/dogseechew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dogseechew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dogseechew.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dogseechew.com/policies/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://dogseechew.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://dogseechew.com/blogs/article
coverage:
  checked: '2026-12-01'
  detail: GraphQL endpoint requires POST for introspection, which is disallowed by policy
  evidence:
  - status: 200
    url: https://dogseechew.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-30'
description: Dogsee Chew is a Himalayan‑sourced dog treat brand that crafts natural, grain‑free chews from yak milk sourced in Uttarakhand and Sikkim. The company emphasizes sustainability, local employment, and preservative‑free nutrition, offering products such as yak chews, supplements, food toppers, and dental health treats. Their mission is to support dogs’ health while giving back to mountain communities.
image: http://dogseechew.com/cdn/shop/files/Dogsee_Logo_black_1.png?v=1782238295
layout: provider
modified: '2026-11-30'
name: Dogseechew
nav: Providers
network: true
overview: 'Dogseechew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dog Food, E-Commerce, Sustainability, Natural Products, and Pet Care.


  Dogseechew''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dogseechew Domain Security
  slug: dogseechew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dogseechew
tags:
- Dog Food
- E-Commerce
- Sustainability
- Natural Products
- Pet Care
website: https://dogseechew.com
---
