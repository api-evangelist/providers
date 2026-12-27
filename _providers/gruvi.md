---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gruvi/plans/gruvi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gruvi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gruvi/llms/gruvi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gruvi-llms.txt
- group: other
  href: https://artifacts.apis.io/gruvi/hosts/gruvi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gruvi-hosts.yml
- group: other
  href: https://artifacts.apis.io/gruvi/vendors/gruvi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gruvi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gruvi.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gruvi.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gruvi.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.gruvi.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.gruvi.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gruvi.io/docs/your-first-day
- group: auth
  href: https://artifacts.apis.io/gruvi/security/gruvi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gruvi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gruvi.io/
coverage:
  checked: '2026-12-03'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.gruvi.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gruvi provides AI‑powered help‑desk software that enables businesses to deliver human‑like support at scale. Its platform combines a chat‑based AI agent named Chloe with knowledge‑base tools, multi‑channel messaging, sentiment analysis, and integrations for Zendesk, Intercom, and other support systems. Gruvi offers free and paid plans, a 14‑day trial, and on‑premise sovereign deployments for high‑compliance environments. The service includes features such as AI‑driven ticket routing, analytics, and customizable web widgets, aiming to improve customer satisfaction while reducing support costs.
image: https://gruvi.ai/og-2026-09b.png
layout: provider
modified: '2026-12-02'
name: Gruvi
nav: Providers
network: true
overview: 'Gruvi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Help Desk, Customer Service, Software-as-a-Service, and Automation.


  Gruvi''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Gruvi Plans Pricing
  plan_count: 4
  slug: gruvi-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gruvi/gruvi-2026-12-08T213458.png
security:
- kind: domain-security
  name: Gruvi Domain Security
  slug: gruvi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gruvi
tags:
- Artificial Intelligence
- Help Desk
- Customer Service
- Software-as-a-Service
- Automation
- Company
website: https://www.gruvi.io/
---
