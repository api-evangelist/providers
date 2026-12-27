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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP tools list for AdAdvisor API
  name: AdAdvisor MCP Tools
  slug: adadvisor-mcp-tools
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/adadvisor-ai/plans/adadvisor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adadvisor-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adadvisor-ai/llms/adadvisor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adadvisor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/adadvisor-ai/well-known/adadvisor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adadvisor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adadvisor-ai/hosts/adadvisor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adadvisor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adadvisor-ai/vendors/adadvisor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adadvisor-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adadvisor.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adadvisor.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://adadvisor.ai/pricing
- group: other
  title: ''
  type: Leadership
  url: https://adadvisor.ai/team
- group: docs
  title: ''
  type: Documentation
  url: https://adadvisor.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://adadvisor.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://adadvisor.ai/docs/user-guide/onboarding-walkthrough
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdAdvisor
- group: auth
  href: https://artifacts.apis.io/adadvisor-ai/security/adadvisor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adadvisor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adadvisor.ai/
- group: commercial
  href: https://artifacts.apis.io/adadvisor-ai/terms/adadvisor-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adadvisor-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adadvisor-ai/privacy/adadvisor-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adadvisor-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adadvisor-ai/eligibility/adadvisor-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adadvisor-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adadvisor-ai/ai-preferences/adadvisor-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adadvisor-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adadvisor-ai/data-license/adadvisor-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adadvisor-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adadvisor/skills
created: '2026-10-31'
description: AdAdvisor is an AI‑powered command center for paid media that automates media buying, campaign management, and creative generation across Meta, Google, TikTok, Snap and other major ad platforms. The platform combines data engineering, machine learning models, and a unified dashboard to help advertisers scale spend, improve ROAS, and reduce manual workload. Founded by a digital‑marketing agency team, AdAdvisor offers a 7‑day free trial and tools such as calculators, generators, and a Nova AI buyer that runs ad accounts autonomously.
layout: provider
modified: '2026-10-31'
name: AdAdvisor
nav: Providers
network: true
overview: 'AdAdvisor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Media Buying, and Marketing Automation.


  AdAdvisor''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: AdAdvisor Plans Pricing
  plan_count: 3
  slug: adadvisor-ai-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 26.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 71.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/adadvisor-ai/adadvisor-ai-2026-12-08T090956.png
security:
- kind: domain-security
  name: AdAdvisor Domain Security
  slug: adadvisor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adadvisor-ai
tags:
- Company
- Artificial Intelligence
- Advertising
- Media Buying
- Marketing Automation
- Software-as-a-Service
website: https://adadvisor.ai/
---
