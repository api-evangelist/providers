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
- description: J2 Health provides a developer portal with resources and documentation for its provider network management platform.
  name: J2 Health API
  slug: j2-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/j2-health/hosts/j2-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/j2-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/j2-health/vendors/j2-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/j2-health-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.j2health.com/
- group: auth
  href: https://artifacts.apis.io/j2-health/security/j2-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/j2-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.j2health.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.j2health.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.j2health.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.j2health.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.j2health.com/terms
coverage:
  checked: '2026-12-04'
  detail: Main website renders content via JavaScript, preventing machine‑readable discovery of API specifications.
  evidence:
  - status: 200
    url: https://www.j2health.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: J2 Health provides intelligent provider network management software for health plans, helping them ensure network adequacy, optimize provider networks, and comply with CMS, state, and employer requirements. Their platform offers data-driven insights, automated outreach, and tools to benchmark and design provider networks, aiming to improve healthcare outcomes and operational efficiency.
image: https://cdn.prod.website-files.com/68d2ead63adcd4776a069981/69150ad0f04f9285a15b0532_opengraph.jpg
layout: provider
modified: '2026-12-04'
name: J2 Health
nav: Providers
network: true
overview: 'J2 Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Provider Network, Software, and Healthcare.


  J2 Health''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/j2-health/j2-health-2026-12-08T221509.png
security:
- kind: domain-security
  name: J2 Health Domain Security
  slug: j2-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: j2-health
tags:
- Company
- Health
- Provider Network
- Software
- Healthcare
website: https://www.j2health.com/
---
