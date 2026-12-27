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
  href: https://artifacts.apis.io/scholarpath/hosts/scholarpath-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scholarpath-hosts.yml
- group: other
  href: https://artifacts.apis.io/scholarpath/vendors/scholarpath-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scholarpath-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scholarpath.com/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://www.scholarpath.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScholarPath
- group: auth
  href: https://artifacts.apis.io/scholarpath/security/scholarpath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scholarpath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scholarpath.com/
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered on the API host.
  evidence:
  - status: 0
    url: https://api.scholarpath.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: ScholarPath provides a platform that connects graduating high school students with colleges, universities, employers, and recruiters, enabling direct messaging and streamlined talent acquisition. The service offers personalized demos, detailed information about educational pathways, and tools to help students make informed decisions about their future careers. Operated by MyScholar LLC, ScholarPath aims to simplify the transition from education to employment through a single, accessible interface.
image: http://static1.squarespace.com/static/6797c80677c35b1e951a77e1/t/679d4dee6166f51fbac311f8/1738362350185/DESE+Letter+-+October+2023.pdf+%282%29.png?format=1500w
layout: provider
modified: '2026-12-21'
name: ScholarPath
nav: Providers
network: true
overview: ScholarPath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Careers, Messaging, Platform, and High School.
random_paper: 17
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScholarPath Domain Security
  slug: scholarpath-domain-security
  summary_line: TLSv1.3 · HSTS
slug: scholarpath
tags:
- Education
- Careers
- Messaging
- Platform
- High School
website: https://www.scholarpath.com/
---
