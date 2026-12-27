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
- description: Shippabo API provides endpoints for shipment management, tracking, and logistics operations as documented in the developer reference.
  name: Shippabo API
  slug: shippabo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/shippabo/llms/shippabo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shippabo-llms.txt
- group: other
  href: https://artifacts.apis.io/shippabo/hosts/shippabo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shippabo-hosts.yml
- group: other
  href: https://artifacts.apis.io/shippabo/vendors/shippabo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shippabo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shippabo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.shippabo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shippabo.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.shippabo.com/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shippabo.com/reference/queries/shipment/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.shippabo.com/en_US/general/how-long-does-onboarding-take
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shippabo.com/
- group: auth
  href: https://artifacts.apis.io/shippabo/security/shippabo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippabo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shippabo.com
coverage:
  checked: '2026-12-21'
  detail: Docs are publicly available but no OpenAPI or other machine‑readable contract was found despite probing common spec URLs on the API host.
  evidence:
  - status: 404
    url: https://api.shippabo.com/openapi.json
  - status: 404
    url: https://api.shippabo.com/openapi.yaml
  - status: 404
    url: https://api.shippabo.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Shippabo provides a cloud‑based logistics platform that helps businesses transform their supply chain operations into a strategic value center. By integrating real‑time shipment tracking, predictive analytics, and automated workflow orchestration, Shippabo enables companies to gain visibility across all stages of freight movement, reduce delays, and optimize costs. The solution supports multi‑modal transport, offers customizable dashboards for stakeholders, and includes APIs for order creation, status updates, carrier management, and analytics reporting. Shippabo’s mission is to empower enterprises to make data‑driven decisions that improve efficiency, customer satisfaction, and overall supply‑chain resilience.
image: https://www.shippabo.com/_astro/og-default.BhaSbsAd_Z1gfmKz.jpeg
layout: provider
modified: '2026-12-21'
name: Shippabo
nav: Providers
network: true
overview: 'Shippabo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, API Platform, Real-Time-Tracking, and Analytics.


  Shippabo''s developer surface includes support, changelog, API reference, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shippabo Domain Security
  slug: shippabo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shippabo
tags:
- Logistics
- Supply Chain
- API Platform
- Real-Time-Tracking
- Analytics
website: https://www.shippabo.com
---
