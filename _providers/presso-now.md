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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Presso provides a marketing automation platform with a developer portal at https://presso.now/docs. The API allows read and write access to connected marketing and commerce tools. Base URL is not publ
  name: Presso API
  slug: presso-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/presso-now/llms/presso-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/presso-now-llms.txt
- group: agent
  href: https://artifacts.apis.io/presso-now/well-known/presso-now-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/presso-now-well-known.yml
- group: other
  href: https://artifacts.apis.io/presso-now/hosts/presso-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/presso-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/presso-now/vendors/presso-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/presso-now-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://presso.now/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://presso.now/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://presso.now/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://presso.now/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/presso-now/security/presso-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presso-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://presso.now/
coverage:
  checked: '2026-11-21'
  detail: Docs are served as a JavaScript‑rendered Next.js site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://presso.now/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Presso is a platform that connects over 20 marketing and commerce tools to AI assistants, enabling both read access and write operations such as adjusting ad budgets, monitoring store health, and automating commerce workflows. Users can integrate Shopify, Google Ads, Meta Ads, GA4, Stripe, ShipStation and many more, allowing AI to retrieve data, analyze performance, and execute actions across channels. The service offers a 14‑day free trial, OAuth‑based connections, and real‑time analytics to help businesses optimize marketing spend and operational efficiency.
image: https://presso.now/images/og-image.png
layout: provider
modified: '2026-11-21'
name: Presso
nav: Providers
network: true
overview: 'Presso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Automation, and Commerce.


  Presso''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Presso Domain Security
  slug: presso-now-domain-security
  summary_line: TLSv1.3 · HSTS
slug: presso-now
tags:
- Company
- Marketing
- Artificial Intelligence
- Automation
- Commerce
website: https://presso.now/
---
