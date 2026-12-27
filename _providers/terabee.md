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
- description: Terabee provides people counting sensors and related data APIs for space optimization.
  name: Terabee API
  slug: terabee-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/terabee/hosts/terabee-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terabee-hosts.yml
- group: build
  href: https://artifacts.apis.io/terabee/packages/terabee-packages.yml
  title: ''
  type: SDKs
  url: packages/terabee-packages.yml
- group: build
  href: https://artifacts.apis.io/terabee/packages/terabee-packages.yml
  title: ''
  type: Packages
  url: packages/terabee-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terabee.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.terabee.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terabee.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Terabee
- group: auth
  href: https://artifacts.apis.io/terabee/security/terabee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terabee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terabee.com/
- group: auth
  href: https://artifacts.apis.io/terabee/security/terabee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terabee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terabee.com/
created: '2026-12-23'
description: Terabee, founded in 2012, develops advanced sensor technologies for people counting, occupancy monitoring, and smart building applications. Originating as a drone inspection specialist and later expanding into Time‑of‑Flight (ToF) sensor modules, the company now offers integrated occupancy and flow counting solutions that help optimize space usage, energy consumption, and operational efficiency in offices, campuses, and public venues. Their privacy‑preserving, camera‑free sensors achieve over 98% accuracy and are deployed worldwide across offices, banks, cafeterias, universities, and conference centers.
image: https://www.terabee.com/wp-content/uploads/2024/10/logo-print.png
layout: provider
modified: '2026-12-23'
name: Terabee
nav: Providers
network: true
overview: 'Terabee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sensors, People Counting, Smart Buildings, and IoT.


  Terabee''s developer surface includes support and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Terabee Domain Security
  slug: terabee-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: terabee
tags:
- Company
- Sensors
- People Counting
- Smart Buildings
- IoT
website: https://www.terabee.com/
---
