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
  href: https://artifacts.apis.io/adaptive-ai/plans/adaptive-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaptive-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adaptive-ai/llms/adaptive-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptive-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/adaptive-ai/hosts/adaptive-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adaptive-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adaptive-ai/vendors/adaptive-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adaptive-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adaptive.ai/
- group: auth
  href: https://artifacts.apis.io/adaptive-ai/security/adaptive-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptive-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adaptive.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://adaptive.ai/about.md
- group: company
  title: ''
  type: Blog
  url: https://adaptive.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://adaptive.ai/pricing
- group: build
  title: ''
  type: Integration
  url: https://adaptive.ai/integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://adaptive.ai/start?flow=onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adaptive.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adaptive.ai/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/adaptive-ai/terms/adaptive-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adaptive-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adaptive-ai/privacy/adaptive-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adaptive-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adaptive-ai/eligibility/adaptive-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adaptive-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive-ai/data-license/adaptive-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adaptive-ai-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No machine‑readable API contract found; attempts to fetch OpenAPI at known paths on api.adaptive.ai all returned 404.
  evidence:
  - status: 404
    url: https://api.adaptive.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: Adaptive is an AI agent platform that lets individuals and teams automate workflows, build full applications, and run AI‑powered operations using plain‑language prompts. Users can connect tools like Gmail, Slack, Google Sheets, and Calendar, then describe outcomes to generate and deploy end‑to‑end solutions, from support inbox handling to custom dashboards and content creation.
image: https://static.acflare.com/thumbnail-e89a-0c4b.png
layout: provider
modified: '2026-10-31'
name: Adaptive
nav: Providers
network: true
overview: 'Adaptive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Business Automation, Workflow Automation, Software-as-a-Service, and Integration.


  Adaptive''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: Adaptive Plans Pricing
  plan_count: 3
  slug: adaptive-ai-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptive-ai/adaptive-ai-2026-12-08T091006.png
security:
- kind: domain-security
  name: Adaptive Domain Security
  slug: adaptive-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: adaptive-ai
tags:
- AI Agents
- Business Automation
- Workflow Automation
- Software-as-a-Service
- Integration
- Enterprise Security
website: https://adaptive.ai/
---
