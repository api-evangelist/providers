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
- group: agent
  href: https://artifacts.apis.io/skyways/llms/skyways-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyways-llms.txt
- group: other
  href: https://artifacts.apis.io/skyways/hosts/skyways-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skyways-hosts.yml
- group: other
  href: https://artifacts.apis.io/skyways/vendors/skyways-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skyways-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skyways/security/skyways-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyways-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skyways.com/
- group: company
  title: ''
  type: Blog
  url: https://www.skyways.com/newsroom/category/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.skyways.com/newsroom
- group: operate
  title: ''
  type: Contact
  url: https://www.skyways.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.skyways.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skyways.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.skyways.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skyways-air-transportation-inc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@skyways_official
- group: other
  title: ''
  type: X
  url: https://x.com/skyways
created: '2026-12-23'
description: Skyways (Skyways Air Transportation Inc., Austin, Texas) designs, builds and operates long-range autonomous hybrid-VTOL aircraft and the software that flies them, serving critical cargo routes for commercial and defense customers. Its SkyReach service flies cargo for customers, with work spanning US military airport-to-airport BVLOS flights, offshore wind and maritime logistics, and partnerships with L3Harris, DSV, Skyports and ANA Holdings. Backed by Y Combinator. Its website publishes no public developer API.
image: https://www.skyways.com/og/home-20261102-cd65d954.jpg
layout: provider
modified: '2026-12-23'
name: Skyways
nav: Providers
network: true
overview: 'Skyways is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Autonomous Aircraft, Cargo Logistics, and Defense.


  Skyways'' developer surface includes engineering blog, FAQ, YouTube channel, and 11 more developer resources.'
plans:
- name: Skyways Plans Pricing
  plan_count: 0
  slug: skyways-plans-pricing
random_paper: 35
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skyways Domain Security
  slug: skyways-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skyways
tags:
- Company
- Drones
- Autonomous Aircraft
- Cargo Logistics
- Defense
- Aerospace
- VTOL
website: https://www.skyways.com/
---
