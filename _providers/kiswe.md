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
- group: operate
  href: https://artifacts.apis.io/kiswe/changelog/kiswe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kiswe-changelog.yml
- group: agent
  href: https://artifacts.apis.io/kiswe/well-known/kiswe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kiswe-well-known.yml
- group: other
  href: https://artifacts.apis.io/kiswe/hosts/kiswe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kiswe-hosts.yml
- group: other
  href: https://artifacts.apis.io/kiswe/vendors/kiswe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kiswe-vendors.yml
- group: build
  href: https://artifacts.apis.io/kiswe/packages/kiswe-packages.yml
  title: ''
  type: SDKs
  url: packages/kiswe-packages.yml
- group: build
  href: https://artifacts.apis.io/kiswe/packages/kiswe-packages.yml
  title: ''
  type: Packages
  url: packages/kiswe-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kiswe.com/news/kiswe-core
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kiswe
- group: auth
  href: https://artifacts.apis.io/kiswe/security/kiswe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiswe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kiswe.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kiswe.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kiswe.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kiswe.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.kiswe.com/hc/en-us
coverage:
  checked: '2026-12-05'
  detail: The OpenAPI spec at https://api.hindsight-cortex.kiswe.com/openapi.json describes a Hindsight product, not Kiswe, and no Kiswe-owned spec was located.
  evidence:
  - status: 200
    url: https://api.hindsight-cortex.kiswe.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kiswe provides a comprehensive direct-to-consumer (D2C) streaming platform enabling brands, sports leagues, and creators to deliver live and on‑demand video experiences. Their cloud‑native solution supports massive audiences, offers flexible monetization tools, fan engagement features, and integrates with third‑party distributors. Kiswe powers events ranging from sports championships to music concerts, delivering scalable, high‑quality streaming worldwide.
image: https://cdn.prod.website-files.com/64875318f571b78fb9c10687/64d4bc08b533d16e8bf49655_kiswe%20og.webp
layout: provider
modified: '2026-12-05'
name: Kiswe
nav: Providers
network: true
overview: 'Kiswe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Video, Consumer, Entertainment, and Sports.


  Kiswe''s developer surface includes changelog, engineering blog, support, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kiswe/kiswe-2026-12-08T222900.png
security:
- kind: domain-security
  name: Kiswe Domain Security
  slug: kiswe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kiswe
tags:
- Streaming
- Video
- Consumer
- Entertainment
- Sports
website: https://www.kiswe.com/
---
