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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.jarmin.ai/press
- group: auth
  href: https://artifacts.apis.io/jarmin/security/jarmin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jarmin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jarmin/security/jarmin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jarmin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jarmin.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jarmin.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jarmin.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/jarmin/terms/jarmin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jarmin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jarmin/privacy/jarmin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jarmin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jarmin/compliance/jarmin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jarmin-compliance.yml
- group: other
  href: https://artifacts.apis.io/jarmin/eligibility/jarmin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jarmin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jarmin/ai-preferences/jarmin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jarmin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jarmin/data-license/jarmin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jarmin-data-license.yml
created: '2026-07-17'
description: Jarmin is a Y Combinator-backed company building autonomous "AI employees" for technical and operational roles — ML engineers, financial analysts, account executives, compliance analysts, data analysts, project managers, and paralegals. Rather than a single chatbot, Jarmin operates a system of proprietary agents, models, and automations that learn a role's responsibilities, connect to a company's internal systems and data sources, experiment with approaches, and run end-to-end workflows autonomously (with optional human approval at key decision points). For ML work this spans domain-specific feature engineering, model selection under constraints, hyperparameter optimization, and deploying production pipelines. Founded by engineers from Meta, Apple, AWS, Lockheed Martin, and JPMorgan Chase, Jarmin targets investment banking, fintech, and legal verticals. This profile was surfaced as a Y Combinator portfolio lead; at enrichment time Jarmin publishes no public developer API, SDKs,
  or API documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jarmin.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.jarmin.ai over HTTP.
  name: Jarmin MCP Server
  slug: jarmin
modified: '2026-10-06'
name: Jarmin
nav: Providers
network: true
overview: 'Jarmin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agentic Systems, and Machine Learning.


  Jarmin''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jarmin/jarmin-2026-07-25T223056.png
security:
- kind: domain-security
  name: Jarmin Domain Security
  slug: jarmin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jarmin Trust Center
  slug: jarmin-trust-center
  summary_line: SOC 2 Type II
slug: jarmin
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agentic Systems
- Machine Learning
- Automation
- AI Employees
- Y Combinator
website: https://jarmin.ai/
---
