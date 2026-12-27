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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jobvalley/well-known/jobvalley-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobvalley-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobvalley/hosts/jobvalley-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobvalley-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobvalley/vendors/jobvalley-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobvalley-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.jobvalley.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jobvalley
- group: auth
  href: https://artifacts.apis.io/jobvalley/security/jobvalley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobvalley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobvalley.com/
coverage:
  checked: '2026-12-04'
  detail: Developer portal at https://portal.jobvalley.com/ returns HTML but no machine‑readable API spec
  evidence:
  - status: 200
    url: https://portal.jobvalley.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Jobvalley is a digital platform that connects students and academic institutions with companies offering flexible, temporary, and project‑based work. Founded in 2008, it provides staffing solutions for industries such as retail, hospitality, logistics, and office administration, helping employers manage peak periods, long‑term staffing needs, and student employment. The platform features a matching algorithm, a client portal, and resources like whitepapers and blogs, aiming to modernize the labor market with fair, autonomous job opportunities.
layout: provider
modified: '2026-12-04'
name: Jobvalley
nav: Providers
network: true
overview: Jobvalley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Staffing, Human Resources, Flexible Work, Student Jobs, and Germany.
random_paper: 8
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 18.4
      score: 6.7
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobvalley/jobvalley-2026-12-08T221925.png
security:
- kind: domain-security
  name: Jobvalley Domain Security
  slug: jobvalley-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jobvalley
tags:
- Staffing
- Human Resources
- Flexible Work
- Student Jobs
- Germany
website: https://jobvalley.com/
---
