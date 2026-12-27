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
- group: agent
  href: https://artifacts.apis.io/helloalma-com/llms/helloalma-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helloalma-com-llms.txt
- group: other
  href: https://artifacts.apis.io/helloalma-com/hosts/helloalma-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helloalma-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helloalma-com/vendors/helloalma-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helloalma-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.helloalma.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://secure.helloalma.com/login
- group: company
  title: ''
  type: Blog
  url: https://helloalma.com/blog
- group: auth
  href: https://artifacts.apis.io/helloalma-com/security/helloalma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloalma-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helloalma.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.helloalma.com/mcp
  - status: 200
    url: https://helloalma.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Alma simplifies access to therapy by providing a platform that connects individuals with high-quality, affordable mental health care. It offers an easy-to-use service for finding therapists, scheduling appointments, and managing care, aiming to improve mental health outcomes through technology and streamlined processes.
image: https://cdn.sanity.io/images/0dljr336/production/8097aa28e5133d47c9e85b8c8c7e02ee42b36d1d-2189x1459.jpg
layout: provider
modified: '2026-10-22'
name: Alma
nav: Providers
network: true
overview: 'Alma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Therapy, Platform, and Healthcare.


  Alma''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helloalma-com/helloalma-com-2026-11-03T133338.png
security:
- kind: domain-security
  name: Alma Domain Security
  slug: helloalma-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: helloalma-com
tags:
- Company
- Mental Health
- Therapy
- Platform
- Healthcare
website: https://helloalma.com/
---
