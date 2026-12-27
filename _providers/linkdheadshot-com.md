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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides endpoints for generating professional CV photos via a remote MCP server. Documentation and pricing are available at the pricing page.
  name: LinkdHeadshot API
  slug: linkdheadshot-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/linkdheadshot-com/plans/linkdheadshot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkdheadshot-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/linkdheadshot-com/llms/linkdheadshot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkdheadshot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkdheadshot-com/well-known/linkdheadshot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkdheadshot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkdheadshot-com/hosts/linkdheadshot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkdheadshot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkdheadshot-com/vendors/linkdheadshot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkdheadshot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkdheadshot.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://linkdheadshot.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkdheadshot.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/linkdheadshot-com/security/linkdheadshot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkdheadshot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkdheadshot.com
- group: docs
  title: ''
  type: Documentation
  url: https://linkdheadshot.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://linkdheadshot.com/pricing
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only markdown docs and pricing are available.
  evidence:
  - status: 200
    url: https://linkdheadshot.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: LinkdHeadshot.com provides an online service that creates professional CV photos. Users can upload a portrait, and the platform automatically removes backgrounds, adjusts lighting, and formats the image to meet country‑specific size requirements for job applications. The tool is free for basic checks and offers paid credits for higher‑resolution outputs. It integrates with a remote MCP server for processing and supports API key authentication for developers.
image: https://linkdheadshot.com/og.jpg
layout: provider
modified: '2026-12-07'
name: LinkdHeadshot.com
nav: Providers
network: true
overview: 'LinkdHeadshot.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CV, Photos, and Resume.


  LinkdHeadshot.com''s developer surface includes support, documentation, pricing, and 9 more developer resources.'
plans:
- name: LinkdHeadshot.com Plans Pricing
  plan_count: 9
  slug: linkdheadshot-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkdheadshot-com/linkdheadshot-com-2026-12-08T224817.png
security:
- kind: domain-security
  name: LinkdHeadshot.com Domain Security
  slug: linkdheadshot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linkdheadshot-com
tags:
- Company
- CV
- Photos
- Resume
website: https://linkdheadshot.com
---
