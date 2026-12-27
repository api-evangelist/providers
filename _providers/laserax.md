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
  href: https://artifacts.apis.io/laserax/hosts/laserax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laserax-hosts.yml
- group: other
  href: https://artifacts.apis.io/laserax/vendors/laserax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laserax-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laserax.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laserax.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.laserax.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.laserax.com/blog
- group: auth
  href: https://artifacts.apis.io/laserax/security/laserax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laserax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laserax.com
coverage:
  checked: '2026-12-05'
  detail: Laserax is a laser manufacturing company with no public API documented.
  evidence:
  - status: 200
    url: https://www.laserax.com
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Laserax is a laser manufacturer specializing in marking, cleaning, welding and related laser solutions for industrial applications. The company provides turnkey laser systems, software, and services to improve production efficiency across sectors such as automotive, aerospace, electronics, and heavy equipment. Their offerings include laser markers, cleaners, welders, texturing services, and custom process development, supported by safety certifications and after‑sales support.
layout: provider
modified: '2026-12-05'
name: Laserax
nav: Providers
network: true
overview: 'Laserax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lasers, Manufacturing, Industrial, and Laser Solutions.


  Laserax''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/laserax/laserax-2026-12-08T223941.png
security:
- kind: domain-security
  name: Laserax Domain Security
  slug: laserax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laserax
tags:
- Company
- Lasers
- Manufacturing
- Industrial
- Laser Solutions
website: https://www.laserax.com
---
