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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/junehomes/llms/junehomes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/junehomes-llms.txt
- group: agent
  href: https://artifacts.apis.io/junehomes/well-known/junehomes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/junehomes-well-known.yml
- group: other
  href: https://artifacts.apis.io/junehomes/hosts/junehomes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/junehomes-hosts.yml
- group: other
  href: https://artifacts.apis.io/junehomes/vendors/junehomes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/junehomes-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://junehomes.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.junehomes.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://junehomes.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://junehomes.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://junehomes.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/junehomes
- group: auth
  href: https://artifacts.apis.io/junehomes/security/junehomes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junehomes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://junehomes.com
coverage:
  checked: '2026-12-04'
  detail: Junehomes provides rental services but does not offer a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://junehomes.com
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Junehomes provides flexible lease solutions for furnished rooms and apartments across major US cities. It offers a streamlined rental experience with pre‑approval, transparent pricing, and no hidden fees. Customers can browse listings, book online, and manage their stay through a modern web platform. The company focuses on convenience, quality housing, and community building for renters seeking short‑term or long‑term stays.
image: https://junehomes.com/og-image.png
layout: provider
modified: '2026-12-04'
name: Junehomes
nav: Providers
network: true
overview: 'Junehomes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Rentals, Flexible Leases, Furnished Housing, and Community.


  Junehomes'' developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/junehomes/junehomes-2026-12-08T222121.png
security:
- kind: domain-security
  name: Junehomes Domain Security
  slug: junehomes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: junehomes
tags:
- Real Estate
- Rentals
- Flexible Leases
- Furnished Housing
- Community
website: https://junehomes.com
---
