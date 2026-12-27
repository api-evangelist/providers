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
  href: https://artifacts.apis.io/praxis-ai-2/plans/praxis-ai-2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/praxis-ai-2-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/praxis-ai-2/security/praxis-ai-2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxis-ai-2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vortexify.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.vortexify.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vortexify.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.vortexify.app/create-account
- group: start
  title: ''
  type: Login
  url: https://www.vortexify.app/sign-in/
- group: operate
  title: ''
  type: Support
  url: mailto:support@vortexify.ai
- group: auth
  title: ''
  type: Compliance
  url: https://www.vortexify.ai/security
- group: agent
  href: https://artifacts.apis.io/praxis-ai-2/llms/praxis-ai-2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praxis-ai-2-llms.txt
created: '2026-07-17'
description: 'Praxis AI is a Y Combinator (Fall 2024) company that now operates as Vortexify (vortexify.ai). Vortexify is an AI-native platform that generates operational software directly from a company''s data: teams connect data sources through 20+ prebuilt connectors (PostgreSQL, MySQL, SQL Server, MongoDB, BigQuery, Redshift, Snowflake, NetSuite, Oracle, S3, Azure Blob, Google Sheets/Drive, SharePoint and more), describe requirements in plain English, and AI agents plan, code, test and deploy backend logic plus custom frontends with no infrastructure to manage. The platform emphasizes building complete apps on operational data rather than just dashboards, with built-in scheduling, serverless compute execution, role-based access control, audit logs, sandboxed environments, token-based authentication, and SOC 2 Type II compliance. Praxis AI was founded by Aditya Tewari (ex-Palantir) and Ransika Liyanage (ex-Tesla, GM, Deloitte), originally focused on manufacturing-specific AI agents for
  predicting and preventing machine failures. This profile was surfaced as a portfolio company of Y Combinator. Vortexify does not currently publish a public developer API, SDK, or OpenAPI specification.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/praxis-ai-2.png
layout: provider
modified: '2026-07-20'
name: Praxis AI (Vortexify)
nav: Providers
network: true
overview: 'Praxis AI (Vortexify) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, No-Code, Data Integration, and Application Development.


  Praxis AI (Vortexify)''s developer surface includes documentation, pricing, signup flow, support, and 6 more developer resources.'
plans:
- name: Praxis AI (Vortexify) Plans Pricing
  plan_count: 4
  slug: praxis-ai-2-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 5
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/praxis-ai-2/praxis-ai-2-2026-09-02T151902.png
security:
- kind: domain-security
  name: Praxis AI (Vortexify) Domain Security
  slug: praxis-ai-2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: praxis-ai-2
tags:
- Company
- Artificial Intelligence
- No-Code
- Data Integration
- Application Development
- AI Agents
- Automation
- Manufacturing
website: https://www.vortexify.ai
---
