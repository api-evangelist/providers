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
- description: API documentation is available at the developer portal, but no machine‑readable contract could be retrieved (HTML page with embedded script).
  name: Kineis API
  slug: kineis-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kineis/hosts/kineis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kineis-hosts.yml
- group: build
  href: https://artifacts.apis.io/kineis/packages/kineis-packages.yml
  title: ''
  type: SDKs
  url: packages/kineis-packages.yml
- group: build
  href: https://artifacts.apis.io/kineis/packages/kineis-packages.yml
  title: ''
  type: Packages
  url: packages/kineis-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kineis.com/conditions-generales-dutilisation/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kineis.com/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://kineis.com/en/news/
- group: company
  title: ''
  type: Blog
  url: https://kineis.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kineis.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kineis
- group: auth
  href: https://artifacts.apis.io/kineis/security/kineis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kineis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kineis.com/
coverage:
  checked: '2026-12-05'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec could be fetched.
  evidence:
  - status: 200
    url: https://developer.kineis.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Kinéis is a satellite IoT operator founded in 2018, providing global connectivity for devices via a constellation of low‑earth‑orbit satellites. The company offers solutions for tracking, monitoring, and alerting across industries such as maritime, agriculture, defense, energy, and infrastructure. Based in France, Kinéis combines public‑private capital, including partners CNES and Bpifrance, to deliver spatial IoT services and space‑based AIS data.
image: https://kineis.com/wp-content/uploads/2024/04/logo-kineis.jpg
layout: provider
modified: '2026-12-05'
name: Kineis
nav: Providers
network: true
overview: 'Kineis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, IoT, Connectivity, and Space.


  Kineis'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kineis/kineis-2026-12-08T222815.png
security:
- kind: domain-security
  name: Kineis Domain Security
  slug: kineis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kineis
tags:
- Company
- Satellite
- IoT
- Connectivity
- Space
website: https://kineis.com/
---
