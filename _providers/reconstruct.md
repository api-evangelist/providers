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
- description: API documentation is provided via a knowledge base but no machine‑readable contract was found.
  name: Reconstruct API
  slug: reconstruct-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reconstructinc.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reconstructinc.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reconstructinc.com/privacy-policy?hsLang=en
- group: start
  title: ''
  type: Login
  url: https://app.reconstructinc.com/login
- group: other
  title: ''
  type: Leadership
  url: https://reconstructinc.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.reconstructinc.com/login
- group: other
  href: https://artifacts.apis.io/reconstruct/hosts/reconstruct-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reconstruct-hosts.yml
- group: other
  href: https://artifacts.apis.io/reconstruct/vendors/reconstruct-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reconstruct-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reconstruct/security/reconstruct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reconstruct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reconstructinc.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.reconstructinc.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.reconstructinc.com
- group: commercial
  title: ''
  type: Pricing
  url: https://reconstructinc.com/pricing
coverage:
  checked: '2026-12-21'
  detail: Documentation is provided via a knowledge base with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://help.reconstructinc.com/hc/en-us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Reconstruct provides remote quality control and progress monitoring solutions for construction projects. Their platform offers 3D reality mapping, digital twin creation, visual command center, photogrammetry, 4D scheduling, and compliance tools, enabling stakeholders to capture, visualize, and report on site conditions from anywhere. The service integrates with BIM workflows, supports multiple industries, and delivers real‑time data to improve project outcomes and safety.
layout: provider
modified: '2026-12-20'
name: Reconstruct
nav: Providers
network: true
overview: 'Reconstruct is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Quality Control, Progress Monitoring, Facilities Assessment, Construction, and Digital Twin.


  Reconstruct''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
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
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reconstruct Domain Security
  slug: reconstruct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reconstruct
tags:
- Remote Quality Control
- Progress Monitoring
- Facilities Assessment
- Construction
- Digital Twin
website: https://reconstructinc.com
---
