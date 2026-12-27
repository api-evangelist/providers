---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lanmao-ai/plans/lanmao-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lanmao-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lanmao-ai/llms/lanmao-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lanmao-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/lanmao-ai/hosts/lanmao-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lanmao-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lanmao-ai/vendors/lanmao-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lanmao-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lanmao.ai/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://lanmao.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lanmao.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/features/copilot/plans
- group: auth
  href: https://artifacts.apis.io/lanmao-ai/security/lanmao-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanmao-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/lanmao-ai/security/lanmao-ai-domain-security.yml
  title: ''
  type: x-coverage
  url: security/lanmao-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lanmao.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://lanmao.ai/mcp
  - status: 200
    url: https://lanmao.ai/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: Lanmao AI operates a curated directory of free AI credits, API trial offers, and free tier services. The site lists 343 verified credits across various AI models, providing daily updates and a Mac menu‑bar app for alerts. Each entry includes usage limits, requirements, and regional availability, with a focus on accessibility for developers worldwide.
image: https://lanmao.ai/assets/og-en.png
layout: provider
modified: '2026-11-14'
name: Lanmao AI
nav: Providers
network: true
overview: 'Lanmao AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Free Credits, Developer Tools, and Marketplace.


  Lanmao AI''s developer surface includes support, pricing, and 9 more developer resources.'
plans:
- name: Lanmao AI Plans Pricing
  plan_count: 1
  slug: lanmao-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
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
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lanmao-ai/lanmao-ai-2026-12-08T223926.png
security:
- kind: domain-security
  name: Lanmao AI Domain Security
  slug: lanmao-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lanmao-ai
tags:
- Artificial Intelligence
- Directory
- Free Credits
- Developer Tools
- Marketplace
website: https://lanmao.ai/
---
