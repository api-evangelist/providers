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
  href: https://artifacts.apis.io/ministryplatform/hosts/ministryplatform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ministryplatform-hosts.yml
- group: other
  href: https://artifacts.apis.io/ministryplatform/vendors/ministryplatform-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ministryplatform-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ministryplatform.com/mp
- group: auth
  title: ''
  type: Security
  url: https://www.acstechnologies.com/ministryplatform/tools/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.acstechnologies.com/company/news/
- group: start
  title: ''
  type: Login
  url: https://customer.ministryplatform.com/Login
- group: other
  title: ''
  type: Leadership
  url: https://www.acstechnologies.com/company/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://www.acstechnologies.com/guides/the-new-generosity-ebook/
- group: auth
  href: https://artifacts.apis.io/ministryplatform/security/ministryplatform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ministryplatform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ministryplatform.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ministryplatform.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: MinistryPlatform provides churches, dioceses, and denominational offices with powerful, flexible church management software. It enables large congregations to manage members, events, contributions, and communications, adapting to the evolving landscape of ministry. The platform offers robust APIs for integration, reporting, and custom development, supporting modern ministry needs.
image: https://www.acstechnologies.com/ministryplatform/wp-content/uploads/sites/13/2022/06/side_icon.png
layout: provider
modified: '2026-11-16'
name: MinistryPlatform
nav: Providers
network: true
overview: 'MinistryPlatform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Church, Management Software, and Integration.


  MinistryPlatform''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 10.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 42.9
    operational_transparency: 9.5
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MinistryPlatform Domain Security
  slug: ministryplatform-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ministryplatform
tags:
- Company
- Church
- Management Software
- Integration
website: https://ministryplatform.com/
---
