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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/obligo/well-known/obligo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obligo-well-known.yml
- group: other
  href: https://artifacts.apis.io/obligo/hosts/obligo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obligo-hosts.yml
- group: other
  href: https://artifacts.apis.io/obligo/vendors/obligo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obligo-vendors.yml
- group: build
  href: https://artifacts.apis.io/obligo/packages/obligo-packages.yml
  title: ''
  type: SDKs
  url: packages/obligo-packages.yml
- group: build
  href: https://artifacts.apis.io/obligo/packages/obligo-packages.yml
  title: ''
  type: Packages
  url: packages/obligo-packages.yml
- group: auth
  href: https://artifacts.apis.io/obligo/security/obligo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obligo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.obligo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.obligo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.obligo.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.obligo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.obligo.com/privacy-policy
coverage:
  checked: '2026-12-17'
  detail: No public API contract discovered; attempts to fetch OpenAPI spec at the API host returned 404.
  evidence:
  - status: 404
    url: https://api.obligo.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Obligo provides a no‑deposit rental solution that simplifies the renting experience for both renters and property managers. By eliminating traditional security deposits, Obligo offers flexible, rent‑based payment options, streamlines lease administration, and reduces upfront costs for renters while ensuring landlords receive guaranteed coverage. The platform integrates with property‑management software, supports AI‑driven compliance, and serves over a million homes across the United States.
image: https://cdn.prod.website-files.com/67e2e8e831a1f5abc86cf756/682c95e29e54e3da845031f2_Opengraph%20Image.svg
layout: provider
modified: '2026-12-17'
name: Obligo
nav: Providers
network: true
overview: 'Obligo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Real Estate, Rentals, and No Deposit.


  Obligo''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Obligo Domain Security
  slug: obligo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: obligo
tags:
- Company
- Fintech
- Real Estate
- Rentals
- No Deposit
website: https://www.obligo.com/
---
