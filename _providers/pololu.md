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
  href: https://artifacts.apis.io/pololu/hosts/pololu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pololu-hosts.yml
- group: build
  href: https://artifacts.apis.io/pololu/packages/pololu-packages.yml
  title: ''
  type: SDKs
  url: packages/pololu-packages.yml
- group: build
  href: https://artifacts.apis.io/pololu/packages/pololu-packages.yml
  title: ''
  type: Packages
  url: packages/pololu-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pololu
- group: auth
  href: https://artifacts.apis.io/pololu/security/pololu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pololu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pololu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pololu.com/docs
- group: operate
  title: ''
  type: Support
  url: https://www.pololu.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.pololu.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.pololu.com/contact
coverage:
  checked: '2026-10-27'
  detail: Pololu provides extensive product documentation but no machine‑readable API specification such as OpenAPI, GraphQL or AsyncAPI was found.
  evidence:
  - status: 404
    url: https://www.pololu.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Pololu designs and manufactures robotics and electronics components, offering a wide range of products such as robot kits, motor controllers, sensors, and custom laser cutting services. Their website provides extensive documentation, product specifications, and support resources for hobbyists, educators, and engineers building projects with Arduino, Raspberry Pi, and other platforms.
image: https://a.pololu-files.com/picture/0J7078.1200x627.jpg?4922c8bb56daed54a188c035bf8fa593
layout: provider
modified: '2026-10-27'
name: Pololu
nav: Providers
network: true
overview: 'Pololu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Electronics, Hobbyist, and Engineering.


  Pololu''s developer surface includes documentation, support, engineering blog, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.2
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
screenshot: https://apis.io/screenshots/pololu/pololu-2026-11-03T141400.png
security:
- kind: domain-security
  name: Pololu Domain Security
  slug: pololu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pololu
tags:
- Company
- Robotics
- Electronics
- Hobbyist
- Engineering
- Open Source
website: https://www.pololu.com/
---
