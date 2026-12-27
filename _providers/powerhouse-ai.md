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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/powerhouse-ai/hosts/powerhouse-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powerhouse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/powerhouse-ai/vendors/powerhouse-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/powerhouse-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/powerhouse-ai/security/powerhouse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerhouse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.powerhouseai.com
- group: start
  title: ''
  type: Login
  url: https://dashboard.powerhouseai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pwh.ai/insight
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powerhouse-ai/
coverage:
  checked: '2026-12-23'
  detail: 'Powerhouse AI sells its warehouse vision scanner and Manager Cockpit only through sales contact and demos: www.pwh.ai (redirected from www.powerhouseai.com) publishes no docs, pricing, llms.txt or API reference, and the only machine host seen, api.powerhouseai.com behind the dashboard.powerhouseai.com customer app, answers 401 with no public onboarding.'
  evidence:
  - status: 200
    url: https://www.pwh.ai/
  - status: 404
    url: https://www.pwh.ai/docs
  - status: 404
    url: https://www.pwh.ai/llms.txt
  - status: 401
    url: https://api.powerhouseai.com/
  - status: 200
    url: https://dashboard.powerhouseai.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Powerhouse AI is a Singapore- and New York-based, Y Combinator (Winter 2022) backed company building vision-powered warehouse automation. Its AI-assisted mobile scanner reads multiple labels at once, extracts data beyond barcodes (text, symbols, dimensions, expiry dates), processes logistics documents such as delivery and purchase orders, and counts boxes on pallets from a single image, while a Manager Cockpit tracks accuracy and productivity across inbound, cycle count and outbound workflows. It sells through sales contact and demos and publishes no public developer API.
image: https://cdn.prod.website-files.com/6676a27dc142b79bf6a39c78/6679a9b925b55e2d00fdef10_Logo-mark_large.png
layout: provider
modified: '2026-12-23'
name: Powerhouse AI
nav: Providers
network: true
overview: 'Powerhouse AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Warehouse Management, Logistics, Computer Vision, and Artificial Intelligence.


  Powerhouse AI''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Powerhouse AI Plans Pricing
  plan_count: 0
  slug: powerhouse-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Powerhouse AI Rate Limits
  slug: powerhouse-ai-rate-limits
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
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
  name: Powerhouse AI Domain Security
  slug: powerhouse-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powerhouse-ai
tags:
- Company
- Warehouse Management
- Logistics
- Computer Vision
- Artificial Intelligence
- Inventory
- Supply Chain
website: https://www.powerhouseai.com
---
