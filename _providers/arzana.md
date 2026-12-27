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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/arzana/security/arzana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arzana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arzana.com
- group: company
  title: ''
  type: Blog
  url: https://www.arzana.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arzana.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arzana.com/legal/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/arzana/llms/arzana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arzana-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arzana-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Arzana.Automation
- group: commercial
  href: https://artifacts.apis.io/arzana/terms/arzana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arzana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arzana/privacy/arzana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arzana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arzana/eligibility/arzana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arzana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arzana/ai-preferences/arzana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arzana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arzana/data-license/arzana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arzana-data-license.yml
created: '2026-07-17'
description: Arzana is an AI-powered Office Execution System for US manufacturers and distributors, founded in 2025 in San Francisco and backed by Y Combinator (Spring 2026). Arzana trains custom models on a factory's historical data and deploys agents that automate back-office work — quoting, estimating, order entry, purchasing, prospecting, outreach, CRM, AP 3-way match, AR tracking, and customer service — alongside a customizable ERP/CRM/MES with every agent pre-installed. Forward-deployed engineers configure each agent per operation; Arzana reports going live in 120 days with 99%+ accuracy. Arzana currently exposes no public developer API, SDK, or documentation surface; it does publish a /llms.txt for agent discovery.
image: https://www.arzana.com/images/generated/linkedin-preview.png
layout: provider
modified: '2026-07-18'
name: Arzana
nav: Providers
network: true
overview: 'Arzana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, ERP, AI Agents, and Automation.


  Arzana''s developer surface includes engineering blog, YouTube channel, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arzana/arzana-2026-07-25T201357.png
security:
- kind: domain-security
  name: Arzana Domain Security
  slug: arzana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arzana
tags:
- Company
- Manufacturing
- ERP
- AI Agents
- Automation
- CRM
- Office Automation
- Distribution
- Y Combinator
website: https://www.arzana.com
---
