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
  href: https://artifacts.apis.io/conversightai/plans/conversightai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conversightai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://conversight.ai/resource-category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://conversight.ai/resource-category/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://conversight.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.conversight.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conversight.ai/platform/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conversight.ai/platform/getting_started/02_login/login.html
- group: commercial
  title: ''
  type: Pricing
  url: https://conversight.ai/choose-your-plan/
- group: start
  title: ''
  type: SignUp
  url: https://csnexus.conversight.dev/
- group: start
  title: ''
  type: Login
  url: https://csnexus.conversight.dev/
- group: company
  title: ''
  type: Blog
  url: https://conversight.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://conversight.ai/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.conversight.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conversight.ai/terms-of-use-3/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conversight.ai/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.conversight.ai/release_notes/index.html
- group: operate
  href: https://artifacts.apis.io/conversightai/changelog/conversightai-changelog.yml
  title: ConverSight release notes (structured)
  type: ChangeLog
  url: changelog/conversightai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://conversight.ai/
- group: design
  href: https://artifacts.apis.io/conversightai/conformance/conversightai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conversightai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/conversightai/security/conversightai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conversightai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/conversightai/llms/conversightai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversightai-llms.txt
- group: other
  href: https://artifacts.apis.io/conversightai/privacy/conversightai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conversightai-privacy-policy.yml
created: '2026-07-17'
description: ConverSight.ai is an agentic decision-intelligence platform for supply chain, giving manufacturing, distribution, and retail organizations AI agents that automate routine planning, procurement, and optimization decisions. Its patented Athena AI engine sits on a Data Workbench, a UniVerse knowledge layer, and a workflow engine, and ships ready-to-deploy agents (Demand Planner, Supply Planner, Production Planner, Procurement, Inventory Optimizer, Supply Assurance, Supplier Scorecard, S&OP Coordinator) across four intelligence levels from conversational assistant to autonomous AI employee. Pre-built connectors and open APIs let it run alongside SAP, Acumatica, Sage, NetSuite, Microsoft Dynamics, Snowflake, QuickBooks, Kinaxis, Fishbowl, and Katana, and the company is a Techstars-backed venture serving 1,500+ supply chain organizations under SOC 2 Type II, ISO 27001, and GDPR compliance.
image: https://conversight.ai/wp-content/uploads/2025/07/ConverSight.ai-Logo-Dark-1.webp
layout: provider
modified: '2026-10-06'
name: ConverSight.ai
nav: Providers
network: true
overview: 'ConverSight.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Supply Chain, Decision Intelligence, and AI Agents.


  ConverSight.ai''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, changelog, and 15 more developer resources.'
plans:
- name: ConverSight.ai Plans Pricing
  plan_count: 3
  slug: conversightai-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 25.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conversightai/conversightai-2026-07-25T210348.png
security:
- kind: domain-security
  name: ConverSight.ai Domain Security
  slug: conversightai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conversightai
tags:
- Company
- Artificial Intelligence
- Supply Chain
- Decision Intelligence
- AI Agents
- Analytics
- Data
- Enterprise
- Manufacturing
website: https://conversight.ai/
---
