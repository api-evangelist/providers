---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/remy-ai/plans/remy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remy-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/remy-ai/hosts/remy-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/remy-ai/vendors/remy-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/remy-ai/security/remy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryremy.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryremy.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/111478927/
coverage:
  checked: '2026-12-23'
  detail: Remy AI is a two-founder warehouse-robotics startup whose only web presence is a single JavaScript-rendered marketing page at www.tryremy.ai (rental robots for 3PL packing and kitting); /llms.txt, /robots.txt, /sitemap.xml and every legal/contact path return 404, api.tryremy.ai and docs.tryremy.ai do not resolve, and no API, SDK, docs or developer program is published (YC lists the company as Inactive).
  evidence:
  - status: 200
    url: https://www.tryremy.ai/
  - status: 404
    url: https://www.tryremy.ai/llms.txt
  - status: 404
    url: https://www.tryremy.ai/sitemap.xml
  - status: 404
    url: https://www.tryremy.ai/privacy
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Remy AI is a San Francisco robotics startup (Y Combinator Winter 2026, founded 2025) building AI-powered dexterous robots for e-commerce third-party logistics (3PL) warehouses. Its robots automate packing stations, kitting, and are being extended to picking and receiving, generating grasps and trajectories on the fly so new SKUs need no reprogramming. Robots are offered on a rental model with a minimum three-month commitment and deploy in under 30 days, optionally integrating with the customer's WMS. Remy AI publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-23'
name: Remy AI
nav: Providers
network: true
overview: 'Remy AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Logistics, and Fulfillment.


  Remy AI''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: Remy AI Plans Pricing
  plan_count: 1
  slug: remy-ai-plans-pricing
random_paper: 12
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remy AI Domain Security
  slug: remy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remy-ai
tags:
- Company
- Robotics
- Warehouse Automation
- Logistics
- Fulfillment
- Artificial Intelligence
- Y Combinator
website: https://www.tryremy.ai/
---
