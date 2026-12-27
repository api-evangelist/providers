---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/verifiedtools-info/plans/verifiedtools-info-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verifiedtools-info-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/verifiedtools-info/well-known/verifiedtools-info-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifiedtools-info-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifiedtools-info/hosts/verifiedtools-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifiedtools-info-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifiedtools-info/vendors/verifiedtools-info-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifiedtools-info-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verifiedtools.info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verifiedtools.info/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.verifiedtools.info/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.verifiedtools.info/blog
- group: auth
  href: https://artifacts.apis.io/verifiedtools-info/security/verifiedtools-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifiedtools-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifiedtools.info/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.verifiedtools.info/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://verifiedtools.info/api/graphql
  - status: 401
    url: https://verifiedtools.info/api/mcp
  - status: 401
    url: https://www.verifiedtools.info/api/graphql
  - status: 401
    url: https://www.verifiedtools.info/api/mcp
  - status: 200
    url: https://verifiedtools.info/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Verified Tools is a directory and launch platform for AI and SaaS tools, helping makers and founders showcase their products, gain visibility, and connect with early adopters. The site offers curated listings, pricing information, and resources such as launch weeks, free visibility checks, and promotional features to accelerate growth and user acquisition for emerging technologies.
image: https://www.verifiedtools.info/opengraph-image?c773d2499e146a79
layout: provider
modified: '2026-11-27'
name: Verified Tools
nav: Providers
network: true
overview: 'Verified Tools is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Directory, Artificial Intelligence, Software-as-a-Service, and Launch Platform.


  Verified Tools'' developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Verified Tools Plans Pricing
  plan_count: 5
  slug: verifiedtools-info-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 17.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Verified Tools Domain Security
  slug: verifiedtools-info-domain-security
  summary_line: TLSv1.3 · DMARC
slug: verifiedtools-info
tags:
- Company
- Directory
- Artificial Intelligence
- Software-as-a-Service
- Launch Platform
website: https://verifiedtools.info/
---
