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
api_count: 1
apis:
- description: Public API for Terracycle enabling integration with collection programs, shipments, brigades, and statistics.
  name: Terracycle API
  slug: terracycle-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/terracycle/vendors/terracycle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/terracycle-vendors.yml
- group: agent
  href: https://artifacts.apis.io/terracycle/well-known/terracycle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terracycle-well-known.yml
- group: other
  href: https://artifacts.apis.io/terracycle/hosts/terracycle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terracycle-hosts.yml
- group: build
  href: https://artifacts.apis.io/terracycle/packages/terracycle-packages.yml
  title: ''
  type: SDKs
  url: packages/terracycle-packages.yml
- group: build
  href: https://artifacts.apis.io/terracycle/packages/terracycle-packages.yml
  title: ''
  type: Packages
  url: packages/terracycle-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terracycle.com/en-US/pages/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.terracycle.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terracycle.com/en-US/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.terracycle.com/en-US/about-terracycle/news
- group: company
  title: ''
  type: Blog
  url: https://blog.terracycle.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.terracycle.com/en-US/pages/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.terracycle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TerraCycle
- group: auth
  href: https://artifacts.apis.io/terracycle/security/terracycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terracycle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terracycle.com/en-AU
coverage:
  checked: '2026-12-23'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.terracycle.com/devportal/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TerraCycle is a global leader in recycling the unrecyclable, offering free and paid programs that turn hard‑to‑recycle waste into reusable materials. The company partners with brands, schools, offices, and communities worldwide to collect and up‑cycle items that typically end up in landfills, aiming to eliminate waste through innovative circular solutions.
image: https://dva1blx501zrw.cloudfront.net/assets/production/assets/application/facebook-og-image-dd833cf918057ce3e9800e8d264e9f92d7082c6bab5074057726f90b8c9a4728.jpg
layout: provider
modified: '2026-12-23'
name: Terracycle
nav: Providers
network: true
overview: 'Terracycle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recycling, Sustainability, Waste Management, and Circular Economy.


  Terracycle''s developer surface includes support, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Terracycle Domain Security
  slug: terracycle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terracycle
tags:
- Company
- Recycling
- Sustainability
- Waste Management
- Circular Economy
website: https://www.terracycle.com/en-AU
---
