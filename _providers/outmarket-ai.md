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
api_count: 1
apis:
- description: API for Outmarket AI platform, enabling integration with insurance agency workflows. Documentation is at the developer portal.
  name: Outmarket AI API
  slug: outmarket-ai-api
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://outmarket.ai/docs/dpa
- group: commercial
  href: https://artifacts.apis.io/outmarket-ai/plans/outmarket-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outmarket-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://outmarket.ai/security
- group: agent
  href: https://artifacts.apis.io/outmarket-ai/llms/outmarket-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outmarket-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/outmarket-ai/hosts/outmarket-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outmarket-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://outmarket.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.outmarket.ai/signIn
- group: auth
  href: https://artifacts.apis.io/outmarket-ai/security/outmarket-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/outmarket-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/outmarket-ai/security/outmarket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outmarket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outmarket.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://outmarket.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://outmarket.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outmarket.ai/docs/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outmarket.ai/docs/terms
coverage:
  checked: '2026-12-18'
  detail: OpenAPI spec endpoints returned 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.outmarket.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-18'
description: Outmarket AI provides an AI-driven platform for insurance agencies and brokers, automating workflow tasks such as proposal building, loss run analysis, and policy checks. The service integrates with major agency management systems like AMS360, Applied Epic, HawkSoft, and others, offering bi‑directional SDKs and APIs to streamline document handling, risk assessment, and quote comparison. Outmarket aims to reduce manual processing time, improve operational efficiency, and increase revenue for insurance professionals.
image: https://framerusercontent.com/assets/fEUH5jID2mefzDmLqm0Z4ChSg.png
layout: provider
modified: '2026-12-18'
name: Outmarket AI
nav: Providers
network: true
overview: 'Outmarket AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Insurance, Employee Benefits, Insurance Brokerage, AI Platform, and Agency Management.


  Outmarket AI''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Outmarket AI Plans Pricing
  plan_count: 2
  slug: outmarket-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 23.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Outmarket AI Domain Security
  slug: outmarket-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Outmarket AI Trust Center
  slug: outmarket-ai-trust-center
  summary_line: SOC 2
slug: outmarket-ai
tags:
- Commercial Insurance
- Employee Benefits
- Insurance Brokerage
- AI Platform
- Agency Management
- Data Insights
website: https://outmarket.ai
---
