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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/proper-job-uk/llms/proper-job-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proper-job-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/proper-job-uk/hosts/proper-job-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proper-job-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/proper-job-uk/vendors/proper-job-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proper-job-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proper-job.uk/terms
- group: operate
  title: ''
  type: Support
  url: https://www.proper-job.uk/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proper-job.uk/privacy
- group: auth
  href: https://artifacts.apis.io/proper-job-uk/security/proper-job-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proper-job-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proper-job.uk/
coverage:
  checked: '2026-11-22'
  detail: No public API documentation or machine‑readable contract was found; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://www.proper-job.uk/api
  reason: not-a-software-company
  state: none
created: '2026-11-22'
description: Proper Job provides a free building cost calculator for UK homeowners, builders, and architects. Users can input project details such as type, size, location, and finishes to receive a guide price and detailed estimate. The platform supports sharing guide links, handling drawing‑based estimates, and offers support resources for project planning and budgeting.
layout: provider
modified: '2026-11-22'
name: Proper Job
nav: Providers
network: true
overview: 'Proper Job is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Real Estate, Calculator, United Kingdom, and Homeowners.


  Proper Job''s developer surface includes support and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 51.8
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proper Job Domain Security
  slug: proper-job-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proper-job-uk
tags:
- Construction
- Real Estate
- Calculator
- United Kingdom
- Homeowners
website: https://www.proper-job.uk/
---
