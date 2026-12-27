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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/loyyal/hosts/loyyal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loyyal-hosts.yml
- group: other
  href: https://artifacts.apis.io/loyyal/vendors/loyyal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loyyal-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.loyyal.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loyyal
- group: auth
  href: https://artifacts.apis.io/loyyal/security/loyyal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loyyal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loyyal.com
- group: company
  title: ''
  type: Blog
  url: https://www.loyyal.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.loyyal.com/contact-us
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.loyyal.com
  - status: 403
    url: https://equityzen.com/company/loyyal
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Loyyal is a blockchain‑powered loyalty platform that enables seamless point exchanges across multiple loyalty programs. It offers modular solutions such as Access Point, Reward Point, Xpand Point, Perk Point, Game Point, Offer Point and GiftOS, helping merchants and program owners automate onboarding, manage partners, and drive incremental revenue through real‑time loyalty point interoperability and AI‑enhanced business tools.
image: https://nexuses.s3.us-east-2.amazonaws.com/logo.png
layout: provider
modified: '2026-12-06'
name: Loyyal
nav: Providers
network: true
overview: 'Loyyal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Loyalty, Blockchain, Fintech, and Software-as-a-Service.


  Loyyal''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 4.8
  previous_composite: 3.3
  provenance: null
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
screenshot: https://apis.io/screenshots/loyyal/loyyal-2026-12-08T225433.png
security:
- kind: domain-security
  name: Loyyal Domain Security
  slug: loyyal-domain-security
  summary_line: TLSv1.3 · HSTS
slug: loyyal
tags:
- Loyalty
- Blockchain
- Fintech
- Software-as-a-Service
website: https://www.loyyal.com
---
