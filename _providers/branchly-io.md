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
  band: agent-ready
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Branchly API provides endpoints for embedding AI tools and analytics.
  name: Branchly API
  slug: branchly-api
artifact_total: 4
asyncapis:
- description: ''
  name: Branchly Io Webhooks
  slug: branchly-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/branchly-io/plans/branchly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/branchly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/branchly-io/asyncapi/branchly-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/branchly-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/branchly-io/conformance/branchly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/branchly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/branchly-io/llms/branchly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/branchly-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/branchly-io/well-known/branchly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/branchly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/branchly-io/hosts/branchly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/branchly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/branchly-io/vendors/branchly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/branchly-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://branchly.io/news
- group: company
  title: ''
  type: Blog
  url: https://branchly.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.branchly.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.branchly.io/public/docs
- group: auth
  href: https://artifacts.apis.io/branchly-io/security/branchly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/branchly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://branchly.io/
created: '2026-11-02'
description: branchly provides an AI layer for websites, enabling visitors to get answers within seconds and turning every question into valuable insights. It offers a conversational AI interface that integrates with website content, delivering real-time responses, analytics, and conversion optimization tools for businesses seeking to enhance user engagement and support.
image: https://branchly.io/cdn-cgi/image/width=1200,height=630,fit=crop,format=jpeg,background=%23FDFCFC/https://branchly.io/_astro/hero_dashboard.BUV7hMSL.png
layout: provider
modified: '2026-11-02'
name: branchly
nav: Providers
network: true
overview: 'branchly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Conversational AI, Analytics, Website Optimization, and Customer Engagement.


  The branchly catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  branchly''s developer surface includes engineering blog, documentation, API reference, and 10 more developer resources.'
plans:
- name: branchly Plans Pricing
  plan_count: 4
  slug: branchly-io-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 17.9
      score: 10.5
      weight: 0.15
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: branchly Domain Security
  slug: branchly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: branchly-io
tags:
- Artificial Intelligence
- Conversational AI
- Analytics
- Website Optimization
- Customer Engagement
- Company
website: https://branchly.io/
---
