---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''http://www.homeaway.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.vrbo.com/?vgdc=HAUS&preferlocale=true — a different registrable domain (homeaway.com -> vrbo.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: Expedia Group
  type: ParentCompany
  url: https://apis.io/providers/expedia-group/
- group: company
  title: ''
  type: Website
  url: http://www.homeaway.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homeaway
- group: auth
  href: https://artifacts.apis.io/homeaway/authentication/homeaway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/homeaway-authentication.yml
- group: build
  href: https://artifacts.apis.io/homeaway/packages/homeaway-packages.yml
  title: ''
  type: Packages
  url: packages/homeaway-packages.yml
- group: build
  href: https://artifacts.apis.io/homeaway/packages/homeaway-packages.yml
  title: ''
  type: SDKs
  url: packages/homeaway-packages.yml
- group: build
  href: https://artifacts.apis.io/homeaway/cli/homeaway-cli.yml
  title: ''
  type: CLI
  url: cli/homeaway-cli.yml
- group: agent
  href: https://artifacts.apis.io/homeaway/well-known/homeaway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homeaway-well-known.yml
- group: auth
  href: https://artifacts.apis.io/homeaway/well-known/homeaway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homeaway-security.txt
- group: auth
  href: https://artifacts.apis.io/homeaway/security/homeaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homeaway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/homeaway/security/homeaway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homeaway-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.expediagroup.com/about/privacy-data-handling-requirements/
created: '2026-07-17'
description: 'HomeAway was an Austin, Texas vacation-rental marketplace that connected travelers with owners and property managers of holiday homes, cabins, condos, and beach houses worldwide. It published a first-party HomeAway API (OAuth 2.0) for listing management, availability and booking synchronization, pricing, and guest communication, along with a Ruby SDK and the hacurl command-line tool from its GitHub organization. HomeAway was acquired by Expedia Group in 2015 and the brand was retired into Vrbo: homeaway.com now redirects to Vrbo and the developer platform is no longer maintained. This profile captures the genuine historical first-party API surface (SDK, CLI, OAuth auth model) that remains publicly available.'
image: https://avatars.githubusercontent.com/u/349558?v=4
layout: provider
modified: '2026-07-19'
name: HomeAway *
nav: Providers
network: true
overview: 'HomeAway * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Vacation Rentals, Travel, and Hospitality.


  HomeAway *''s developer surface includes authentication, CLI, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homeaway/homeaway-2026-10-11T190215.png
security:
- kind: authentication
  name: HomeAway * Authentication
  slug: homeaway-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HomeAway * Domain Security
  slug: homeaway-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: HomeAway * Vulnerability Disclosure
  slug: homeaway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: homeaway
tags:
- Company
- Consumer
- Vacation Rentals
- Travel
- Hospitality
- Marketplace
- Booking
- Property Management
website: http://www.homeaway.com/
---
