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
  href: https://artifacts.apis.io/klearly/hosts/klearly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klearly-hosts.yml
- group: other
  href: https://artifacts.apis.io/klearly/vendors/klearly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klearly-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://see.klearly.com/newsroom
- group: auth
  href: https://artifacts.apis.io/klearly/security/klearly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klearly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.klearly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.klearly.com/platform
- group: company
  title: ''
  type: Blog
  url: https://see.klearly.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klearly.com/privacy-statement
coverage:
  checked: '2026-12-05'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.klearly.com/platform
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Klearly provides revenue growth software for B2B sales, marketing, and customer success teams. Its platform aggregates data across accounts, offers AI‑driven recommendations, and presents a unified view to help teams prioritize actions, predict opportunities, and drive predictable revenue growth. Founded to replace fragmented dashboards, Klearly emphasizes real‑time insights, objective data analysis, and a culture of empathy, trust, growth, and joy.
layout: provider
modified: '2026-12-05'
name: Klearly
nav: Providers
network: true
overview: 'Klearly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Revenue Growth, Sales, and Marketing.


  Klearly''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.45
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klearly/klearly-2026-12-08T222959.png
security:
- kind: domain-security
  name: Klearly Domain Security
  slug: klearly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klearly
tags:
- Company
- Software-as-a-Service
- Revenue Growth
- Sales
- Marketing
- Customer Success
website: https://www.klearly.com/
---
