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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tiretutor/llms/tiretutor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiretutor-llms.txt
- group: other
  href: https://artifacts.apis.io/tiretutor/hosts/tiretutor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiretutor-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiretutor/vendors/tiretutor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiretutor-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiretutor.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiretutor
- group: auth
  href: https://artifacts.apis.io/tiretutor/security/tiretutor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiretutor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiretutor.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tiretutor.ai/pricing
- group: company
  title: ''
  type: AboutUs
  url: https://www.tiretutor.ai/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.tiretutor.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.tiretutor.ai/news
created: '2026-10-21'
description: TireTutor provides an AI‑driven platform that streamlines tire sourcing, estimates, checkout, and repair management. The all‑in‑one solution integrates CRM, inventory, and analytics to help retailers and service centers optimize operations, reduce costs, and improve customer experience through intelligent automation and data‑driven insights.
image: https://www.tiretutor.ai/og-image.jpg?v=2
layout: provider
modified: '2026-10-21'
name: TireTutor
nav: Providers
network: true
overview: 'TireTutor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Artificial Intelligence, Platform, and Retail.


  TireTutor''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiretutor/tiretutor-2026-11-03T144816.png
security:
- kind: domain-security
  name: TireTutor Domain Security
  slug: tiretutor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiretutor
tags:
- Company
- Automotive
- Artificial Intelligence
- Platform
- Retail
website: https://tiretutor.com
---
