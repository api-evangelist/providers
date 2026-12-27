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
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/university-of-colorado-boulder/well-known/university-of-colorado-boulder-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-colorado-boulder-data-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-colorado-boulder/well-known/university-of-colorado-boulder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-colorado-boulder-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-colorado-boulder/hosts/university-of-colorado-boulder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/university-of-colorado-boulder-hosts.yml
- group: other
  href: https://artifacts.apis.io/university-of-colorado-boulder/vendors/university-of-colorado-boulder-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/university-of-colorado-boulder-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.colorado.edu/
- group: start
  title: ''
  type: SignUp
  url: https://ugrad.apply.colorado.edu/register/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.colorado.edu/compliance/policies/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.colorado.edu/today/media
- group: auth
  href: https://artifacts.apis.io/university-of-colorado-boulder/security/university-of-colorado-boulder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-colorado-boulder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.colorado.edu
coverage:
  checked: '2026-12-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: failed
    url: https://api.colorado.edu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: The University of Colorado Boulder is a public research university founded in 1876, located in Boulder, Colorado. It offers a wide range of undergraduate, graduate, and professional programs across many disciplines, conducts extensive research, and engages with industry and community partners. The university provides various APIs for campus services, data portals, and research resources, supporting developers and scholars in accessing academic, financial, and operational information.
layout: provider
modified: '2026-12-25'
name: University of Colorado Boulder
nav: Providers
network: true
overview: 'University of Colorado Boulder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  University of Colorado Boulder''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: University of Colorado Boulder Domain Security
  slug: university-of-colorado-boulder-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: university-of-colorado-boulder
tags:
- Company
website: https://www.colorado.edu
---
