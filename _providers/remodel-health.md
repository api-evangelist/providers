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
  href: https://artifacts.apis.io/remodel-health/hosts/remodel-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remodel-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/remodel-health/vendors/remodel-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remodel-health-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remodelhealth.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://remodelhealth.com/news
- group: company
  title: ''
  type: Blog
  url: https://remodelhealth.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.remodelhealth.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RemodelHealth
- group: auth
  href: https://artifacts.apis.io/remodel-health/security/remodel-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remodel-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remodelhealth.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://remodelhealth.com/mcp
  - status: 403
    url: https://legal.remodelhealth.com/mcp
  - status: 200
    url: https://remodelhealth.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Remodel Health is a financial technology company that provides end‑to‑end CHOICE Arrangement (formerly ICHRA) administration for employers and brokers across the United States. Founded in 2015 and headquartered in Indianapolis, it offers a platform to design, comply with, enroll, and manage individual health benefit plans, serving over 100,000 members and operating in 50 states. The service emphasizes technology‑driven empathy, allowing employees to choose their own health coverage while giving employers predictable costs.
image: https://remodelhealth.com/hubfs/Remodel%20Health/Featured%20Images/Why%20Remodel%20Health_Featured.jpg
layout: provider
modified: '2026-12-20'
name: Remodel Health
nav: Providers
network: true
overview: 'Remodel Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fintech, Benefits, ICHRA, and Employer.


  Remodel Health''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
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
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remodel Health Domain Security
  slug: remodel-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: remodel-health
tags:
- Health
- Fintech
- Benefits
- ICHRA
- Employer
website: https://remodelhealth.com/
---
