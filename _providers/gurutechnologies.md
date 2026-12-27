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
  href: https://artifacts.apis.io/gurutechnologies/hosts/gurutechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gurutechnologies-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gurutechnologies.net/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.gurutechnologies.net/api/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.gurutechnologies.net/blog
- group: auth
  href: https://artifacts.apis.io/gurutechnologies/security/gurutechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gurutechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gurutechnologies.net
coverage:
  checked: '2026-12-03'
  detail: No public API documentation or OpenAPI spec was found; attempts to fetch common spec URLs on api.gurutechnologies.net returned 404.
  evidence:
  - status: 404
    url: https://api.gurutechnologies.net/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Guru Technologies, located in Layton, Utah, is a leading provider of innovative custom software development, cloud solutions, and DevOps services. Founded in 2005, the company offers web, mobile, backend, AI, and data management services to businesses of all sizes. Their expertise includes cloud computing, database solutions, and data analytics, delivering reliable, secure, cost‑effective applications. Guru Technologies emphasizes customer satisfaction, providing end‑to‑end consulting, development, and ongoing support. They serve clients worldwide and hold certifications such as UEI GD9FBTH8ZKL3 and CAGE 8EES9.
image: https://www.gurutechnologies.net/wp-content/uploads/2024/07/Guru-TV-Logos.png
layout: provider
modified: '2026-12-02'
name: Gurutechnologies
nav: Providers
network: true
overview: 'Gurutechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Development, Cloud Services, DevOps, and Custom Applications.


  Gurutechnologies'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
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
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gurutechnologies/gurutechnologies-2026-12-08T213625.png
security:
- kind: domain-security
  name: Gurutechnologies Domain Security
  slug: gurutechnologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gurutechnologies
tags:
- Company
- Software Development
- Cloud Services
- DevOps
- Custom Applications
website: https://www.gurutechnologies.net
---
