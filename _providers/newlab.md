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
  href: https://artifacts.apis.io/newlab/hosts/newlab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newlab-hosts.yml
- group: other
  href: https://artifacts.apis.io/newlab/vendors/newlab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newlab-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.newlab.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.newlab.com/team
- group: auth
  href: https://artifacts.apis.io/newlab/security/newlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.newlab.com/
- group: company
  title: ''
  type: Blog
  url: https://www.newlab.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newlab.com/privacy-policy
coverage:
  checked: '2026-12-16'
  detail: Newlab operates as a venture platform with no public developer API.
  evidence:
  - status: 0
    url: https://api.newlab.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Newlab is a venture platform that supports critical‑technology startups by providing infrastructure, capital, and industry partnerships. It operates hubs in Brooklyn, Detroit, New Orleans, Riyadh and other locations, fostering the commercialization of technologies that will shape the future economy. Newlab offers mentorship, prototyping facilities, and access to investors, aiming to reduce the high failure rate of deep‑tech ventures and accelerate their path to market.
layout: provider
modified: '2026-12-16'
name: Newlab
nav: Providers
network: true
overview: 'Newlab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Platform, Critical Technology, Startup Support, Innovation Hub, and Infrastructure.


  Newlab''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Newlab Domain Security
  slug: newlab-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: newlab
tags:
- Venture Platform
- Critical Technology
- Startup Support
- Innovation Hub
- Infrastructure
website: https://www.newlab.com/
---
