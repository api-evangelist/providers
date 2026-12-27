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
- description: API documentation referenced from the Help Center but no machine-readable spec was found.
  name: Powerside API
  slug: powerside-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/powerside/llms/powerside-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powerside-llms.txt
- group: agent
  href: https://artifacts.apis.io/powerside/well-known/powerside-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/powerside-well-known.yml
- group: other
  href: https://artifacts.apis.io/powerside/hosts/powerside-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powerside-hosts.yml
- group: other
  href: https://artifacts.apis.io/powerside/vendors/powerside-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/powerside-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powerside.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powerside.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://powerside.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.powerside.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Powerside
- group: auth
  href: https://artifacts.apis.io/powerside/security/powerside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerside-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powerside.com/
coverage:
  checked: '2026-12-19'
  detail: Help Center provides documentation but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://api.powerside.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Powerside provides advanced power quality measurement and monitoring solutions for industrial, utility, and commercial applications. Their portfolio includes hardware such as the PQube series power analyzers, PQ Edge monitors, and microPMU synchrophasors, as well as cloud software like QubeScan for data analytics. The company focuses on ensuring peak power performance, offering services ranging from engineering consulting to compliance testing, and supports a wide range of industries including semiconductor manufacturing, data centers, and EV charging.
image: https://powerside.com/wp-content/themes/powerside/img/powerside-social.jpg
layout: provider
modified: '2026-12-19'
name: Powerside
nav: Providers
network: true
overview: 'Powerside is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Power Quality, Industrial, Utilities, Monitoring, and Engineering.


  Powerside''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 13.2
      score: 12.8
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 8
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
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Powerside Domain Security
  slug: powerside-domain-security
  summary_line: TLSv1.3 · DMARC
slug: powerside
tags:
- Power Quality
- Industrial
- Utilities
- Monitoring
- Engineering
website: https://powerside.com/
---
