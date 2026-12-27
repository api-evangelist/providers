---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
api_count: 1
apis:
- description: GraphQL API providing AI visibility audit data and insights.
  name: Beket AI GraphQL API
  slug: beket-ai-graphql-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/beket-ai/llms/beket-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beket-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/beket-ai/hosts/beket-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beket-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/beket-ai/vendors/beket-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beket-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/beket-ai/security/beket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beket.ai/
- group: company
  title: ''
  type: Blog
  url: https://beket.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://beket.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beket.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beket.ai/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://beket.ai/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://beket.ai/demo/
- group: commercial
  href: https://artifacts.apis.io/beket-ai/terms/beket-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beket-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beket-ai/privacy/beket-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beket-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beket-ai/eligibility/beket-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beket-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beket-ai/ai-preferences/beket-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beket-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beket-ai/data-license/beket-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beket-ai-data-license.yml
created: '2026-11-02'
description: Beket AI provides AI visibility audit services that evaluate how large language models such as ChatGPT, Gemini, Perplexity, Microsoft Copilot, Google AI Overviews and Google AI Mode describe a business, flag inaccuracies, and suggest automated on‑site fixes. The platform offers a free one‑time audit and paid subscription plans for continuous monitoring, content generation and reporting.
image: https://beket.ai/logo.png
layout: provider
modified: '2026-11-02'
name: Beket AI
nav: Providers
network: true
overview: 'Beket AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Brands, Monitoring, and Analytics.


  Beket AI''s developer surface includes engineering blog, pricing, support, getting-started guide, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.07
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Beket AI Authentication
  slug: beket-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Beket AI Domain Security
  slug: beket-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beket-ai
tags:
- Company
- Artificial Intelligence
- Brands
- Monitoring
- Analytics
website: https://beket.ai/
---
