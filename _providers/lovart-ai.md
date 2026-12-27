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
    consent_identity: signal
    delegated_identity: served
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lovart AI provides an AI design agent platform with documentation at https://www.lovart.ai/docs/getting-started/how-lovart-works
  name: Lovart AI Docs
  slug: lovart-ai-docs
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lovart-ai/llms/lovart-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovart-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lovart-ai/well-known/lovart-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lovart-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lovart-ai/hosts/lovart-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lovart-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lovart-ai/vendors/lovart-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lovart-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lovart.ai/features/privacy-first-design
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lovart.ai/blog/pricing-page-meta-optimization
- group: company
  title: ''
  type: Blog
  url: https://www.lovart.ai/blog/kling-ai
- group: auth
  href: https://artifacts.apis.io/lovart-ai/security/lovart-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovart-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovart.ai
coverage:
  checked: '2026-12-14'
  detail: Docs are rendered via JavaScript shell; no machine‑readable spec discovered after rendering attempts.
  evidence:
  - status: 200
    url: https://lovart.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: 'Lovart Ai is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: https://assets-persist.lovart.ai/img/0ec3ec8352e24750bddb7764c24e81e1/d161b5ccddb06a2eb84f154ee56b0d95d75703e5.png
layout: provider
modified: '2026-12-14'
name: Lovart Ai
nav: Providers
network: true
overview: 'Lovart Ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Lovart Ai''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lovart Ai Domain Security
  slug: lovart-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lovart-ai
tags:
- Company
website: https://lovart.ai
---
