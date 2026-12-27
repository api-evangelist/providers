---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: Froda provides AI governance platform with APIs documented in their Docs site.
  name: Froda API
  slug: froda-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/froda/llms/froda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/froda-llms.txt
- group: commercial
  href: https://artifacts.apis.io/froda/plans/froda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/froda-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: https://www.froda.se/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.froda.se/legalt/integritetspolicy
- group: company
  title: ''
  type: Newsroom
  url: https://www.froda.se/om-oss/press
- group: docs
  title: ''
  type: Documentation
  url: https://developer.froda.se/
- group: other
  href: https://artifacts.apis.io/froda/hosts/froda-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/froda-hosts.yml
- group: other
  href: https://artifacts.apis.io/froda/vendors/froda-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/froda-vendors.yml
- group: auth
  href: https://artifacts.apis.io/froda/security/froda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/froda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://froda.se
coverage:
  checked: '2026-12-18'
  detail: Documentation is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.froda.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Froda AI provides a runtime governance control plane for AI agents, offering deterministic policy enforcement, auditing, and compliance in real time. The platform enables developers to enforce, monitor, and audit autonomous AI tool calls, ensuring responsible AI usage across applications.
image: https://cdn.prod.website-files.com/65d358d428652e16ad733180/671a2eea44cc8d2c0d07ad9b_opengraph.webp
layout: provider
modified: '2026-12-02'
name: Froda AI
nav: Providers
network: true
overview: 'Froda AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Froda AI''s developer surface includes support, documentation, and 8 more developer resources.'
plans:
- name: Froda AI Plans Pricing
  plan_count: 3
  slug: froda-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/froda/froda-2026-12-08T210854.png
security:
- kind: domain-security
  name: Froda AI Domain Security
  slug: froda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: froda
tags:
- Company
website: https://froda.se
---
