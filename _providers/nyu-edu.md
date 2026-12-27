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
  href: https://artifacts.apis.io/nyu-edu/hosts/nyu-edu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyu-edu-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyu-edu/vendors/nyu-edu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nyu-edu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nyu-edu/security/nyu-edu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyu-edu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyu.edu/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 302
    url: https://nyu.edu/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: New York University (NYU) is a private research university in New York City, offering a wide range of undergraduate, graduate, and professional programs across multiple campuses worldwide. NYU emphasizes interdisciplinary learning, global engagement, and innovative research, fostering a vibrant academic community that spans fields such as arts, sciences, business, law, and technology. The university provides extensive resources, including libraries, labs, and cultural initiatives, supporting students and faculty in advancing knowledge and societal impact.
layout: provider
modified: '2026-11-20'
name: New York University
nav: Providers
network: true
overview: New York University is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include University, Education, Research, New York, and Higher Education.
random_paper: 31
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New York University Domain Security
  slug: nyu-edu-domain-security
  summary_line: DMARC
slug: nyu-edu
tags:
- University
- Education
- Research
- New York
- Higher Education
website: https://nyu.edu/
---
