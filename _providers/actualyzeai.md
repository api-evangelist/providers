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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/actualyzeai/plans/actualyzeai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actualyzeai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://actualyze.ai/insights/feed
- group: company
  title: ''
  type: BlogRSS
  url: https://actualyze.ai/feed.xml
- group: auth
  href: https://artifacts.apis.io/actualyzeai/security/actualyzeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actualyzeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://actualyze.ai
- group: company
  title: ''
  type: About
  url: https://actualyze.ai/about
- group: company
  title: ''
  type: Blog
  url: https://actualyze.ai/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://actualyze.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/actualyze-ai
- group: operate
  title: ''
  type: Support
  url: https://actualyze.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://actualyze.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://actualyze.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/actualyzeai/
- group: other
  title: ''
  type: X
  url: https://x.com/actualyzeai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/actualyzeai
- group: agent
  href: https://artifacts.apis.io/actualyzeai/llms/actualyzeai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actualyzeai-llms.txt
- group: other
  href: https://artifacts.apis.io/actualyzeai/privacy/actualyzeai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actualyzeai-privacy-policy.yml
created: '2026-07-17'
description: Actualyze AI is an enterprise AI governance and management company building tools that give organizations the visibility and control they need to adopt AI at scale without slowing their teams down. Founded by Rafi Khardalian (CEO) and Sean Lynch (CTO) — veterans of building and operating distributed systems at global scale — the company designs for regulated industries from day one, embedding compliance, defense-in-depth data protection, comprehensive audit logging, and continuous monitoring into the platform rather than bolting it on. Surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network.
image: https://actualyze.ai/og-default.png
layout: provider
modified: '2026-10-06'
name: Actualyze AI
nav: Providers
network: true
overview: 'Actualyze AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Governance, Enterprise AI, and Compliance.


  Actualyze AI''s developer surface includes engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Actualyze AI Plans Pricing
  plan_count: 2
  slug: actualyzeai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/actualyzeai/actualyzeai-2026-07-25T181535.png
security:
- kind: domain-security
  name: Actualyze AI Domain Security
  slug: actualyzeai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: actualyzeai
tags:
- Company
- Artificial Intelligence
- AI Governance
- Enterprise AI
- Compliance
- Security
- Machine Learning
- Observability
website: https://actualyze.ai
---
