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
- group: company
  title: ''
  type: Website
  url: https://www.control4.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.control4.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.control4.com/docs/
- group: other
  title: ''
  type: DriverWorks
  url: https://control4.github.io/docs-driverworks-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/control4
- group: company
  title: ''
  type: Blog
  url: https://www.control4.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.control4.com/
- group: start
  title: ''
  type: SignUp
  url: https://customer.control4.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snapone.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snapone.com/legal
- group: build
  href: https://artifacts.apis.io/control4/packages/control4-packages.yml
  title: ''
  type: Packages
  url: packages/control4-packages.yml
- group: build
  href: https://artifacts.apis.io/control4/packages/control4-packages.yml
  title: ''
  type: SDKs
  url: packages/control4-packages.yml
- group: agent
  href: https://artifacts.apis.io/control4/llms/control4-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/control4-llms.txt
- group: auth
  href: https://artifacts.apis.io/control4/security/control4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/control4-domain-security.yml
created: '2026-07-17'
description: Control4 is a smart home and building automation platform, now part of Snap One / ADI Global (Resideo), headquartered in Salt Lake City, Utah. It unifies control of lighting, audio/video, home theater, climate, security, shades, and voice across residential and commercial spaces through a single interface on smartphones, touchscreens, and on-wall keypads. Control4 is delivered through a network of certified integrators rather than direct-to-consumer sales, and interoperates with more than 25,000 third-party devices. For developers it offers the DriverWorks SDK (a Lua-based framework for building device drivers), the Control4 Developer Portal for OAuth application registration against the Control4 cloud, and public first-party libraries on GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/control4.png
layout: provider
modified: '2026-07-18'
name: Control4
nav: Providers
network: true
overview: 'Control4 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Smart Home, Home Automation, and Building Automation.


  Control4''s developer surface includes documentation, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/control4/control4-2026-07-25T210346.png
security:
- kind: domain-security
  name: Control4 Domain Security
  slug: control4-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: control4
tags:
- Company
- IoT
- Smart Home
- Home Automation
- Building Automation
- Lighting Control
- Audio Video
- Drivers
website: https://www.control4.com/
---
