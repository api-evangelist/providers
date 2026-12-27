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
api_count: 1
apis:
- description: API for Howbuild platform, as described in the developer portal.
  name: Howbuild API
  slug: howbuild-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/howbuild/hosts/howbuild-hosts.yml
  title: ''
  type: Hosts
  url: hosts/howbuild-hosts.yml
- group: other
  href: https://artifacts.apis.io/howbuild/vendors/howbuild-vendors.yml
  title: ''
  type: Vendors
  url: vendors/howbuild-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://auth.howbuild.com/signup
- group: company
  title: ''
  type: Newsroom
  url: https://with.howbuild.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/howbuild
- group: auth
  href: https://artifacts.apis.io/howbuild/security/howbuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howbuild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.howbuild.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.howbuild.com/application
- group: company
  title: ''
  type: Blog
  url: https://blog.howbuild.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.howbuild.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.howbuild.com/support/partnership
coverage:
  checked: '2026-12-03'
  detail: Developer portal pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 0
    url: https://api.howbuild.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Howbuild provides a comprehensive platform for construction project management, connecting owners, architects, contractors, and consultants. Their services cover everything from initial feasibility studies, budgeting, and design coordination to construction execution, real‑estate consulting, and post‑completion asset management. By offering a one‑stop solution, Howbuild aims to increase transparency, reduce disputes, and streamline workflows across the entire building lifecycle.
image: https://www.howbuild.com/meta_image.png
layout: provider
modified: '2026-12-03'
name: Howbuild
nav: Providers
network: true
overview: 'Howbuild is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Howbuild''s developer surface includes signup flow, engineering blog, pricing, support, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/howbuild/howbuild-2026-12-08T215208.png
security:
- kind: domain-security
  name: Howbuild Domain Security
  slug: howbuild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: howbuild
tags:
- Company
website: https://www.howbuild.com
---
