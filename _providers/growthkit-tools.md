---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
api_count: 1
apis:
- description: GrowthKit provides a set of marketing and sales tools accessible via API as described in their documentation.
  name: GrowthKit API
  slug: growthkit-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/growthkit-tools/plans/growthkit-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthkit-tools-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/growthkit-tools/llms/growthkit-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthkit-tools-llms.txt
- group: other
  href: https://artifacts.apis.io/growthkit-tools/hosts/growthkit-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growthkit-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/growthkit-tools/vendors/growthkit-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growthkit-tools-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://growthkit.tools/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://growthkit.tools/en/blog
- group: auth
  href: https://artifacts.apis.io/growthkit-tools/security/growthkit-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthkit-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growthkit.tools/
coverage:
  detail: No OpenAPI or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://growthkit.tools/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GrowthKit provides tools and consulting to help marketing and sales teams align their CRM and pipeline, addressing revenue stagnation. Their platform offers positioning, execution guidance, and integrated solutions to accelerate growth for SaaS businesses.
image: https://growthkit.tools/og-image.png
layout: provider
modified: '2026-11-10'
name: GrowthKit
nav: Providers
network: true
overview: 'GrowthKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Marketing, Sales, Consulting, and Growth.


  GrowthKit''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: GrowthKit Plans Pricing
  plan_count: 5
  slug: growthkit-tools-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growthkit-tools/growthkit-tools-2026-12-08T213440.png
security:
- kind: domain-security
  name: GrowthKit Domain Security
  slug: growthkit-tools-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: growthkit-tools
tags:
- Software-as-a-Service
- Marketing
- Sales
- Consulting
- Growth
website: https://growthkit.tools/
---
