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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tasklet-2/security/tasklet-2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tasklet-2-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tasklet-2/plans/tasklet-2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tasklet-2-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://tasklet.ai/blog.xml
- group: company
  title: ''
  type: Website
  url: https://tasklet.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tasklet.ai/learn/guide
- group: docs
  title: ''
  type: Documentation
  url: https://tasklet.ai/learn/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://tasklet.ai/learn/guide
- group: company
  title: ''
  type: Blog
  url: https://tasklet.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://tasklet.ai/changelog
- group: operate
  href: https://artifacts.apis.io/tasklet-2/changelog/tasklet-2-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tasklet-2-changelog.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tasklet.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tasklet.ai/login
- group: start
  title: ''
  type: Login
  url: https://tasklet.ai/login
- group: operate
  title: ''
  type: Support
  url: https://tasklet.ai/learn/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tasklet.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tasklet.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/tasklet-2/security/tasklet-2-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tasklet-2-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tasklet.ai/
- group: auth
  href: https://artifacts.apis.io/tasklet-2/security/tasklet-2-trust-center.yml
  title: ''
  type: Compliance
  url: security/tasklet-2-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/tasklet-2/llms/tasklet-2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tasklet-2-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taskletai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/taskletai
- group: commercial
  href: https://artifacts.apis.io/tasklet-2/terms/tasklet-2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tasklet-2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tasklet-2/privacy/tasklet-2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tasklet-2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tasklet-2/compliance/tasklet-2-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tasklet-2-compliance.yml
- group: other
  href: https://artifacts.apis.io/tasklet-2/eligibility/tasklet-2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tasklet-2-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tasklet-2/data-license/tasklet-2-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tasklet-2-data-license.yml
created: '2026-07-17'
description: Tasklet is a cloud AI agent operating system for knowledge work. Teams describe tasks in plain English and Tasklet builds autonomous agents that connect to thousands of apps, any HTTP API, or MCP servers, then take real actions on their behalf — pulling reports, updating CRMs, triaging email, processing data, running browser automation, executing code, and generating custom apps. Agents run in the cloud 24/7 on schedules or event triggers so they can own ongoing workflows. Founded in 2025 by Andrew Lee and Jonny Dimond (ex-Firebase / Shortwave), Tasklet is a Y Combinator company (S26) that has raised $20M from Union Square Ventures, Lightspeed, Jeff Dean, and the Collison brothers. Tasklet is a consumer of APIs and MCP servers rather than a public developer-API provider; it exposes no OpenAPI, SDKs, or REST reference of its own.
image: https://tasklet.ai/og-image.png
layout: provider
modified: '2026-10-06'
name: Tasklet
nav: Providers
network: true
overview: 'Tasklet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Platform, Workflow Automation, and Knowledge Work.


  Tasklet''s developer surface includes documentation, getting-started guide, engineering blog, changelog, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Tasklet Plans Pricing
  plan_count: 4
  slug: tasklet-2-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 31.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 31.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tasklet-2/tasklet-2-2026-09-02T162549.png
security:
- kind: domain-security
  name: Tasklet Domain Security
  slug: tasklet-2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tasklet Trust Center
  slug: tasklet-2-trust-center
  summary_line: SOC 2
slug: tasklet-2
tags:
- Company
- AI Agents
- Agent Platform
- Workflow Automation
- Knowledge Work
- MCP
- Integration
- Artificial Intelligence
website: https://tasklet.ai
---
