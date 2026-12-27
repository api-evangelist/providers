---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://events.userlens.io
  baseurl_source: declared
  description: User identification, company grouping, and event ingestion
  name: Userlens Events API
  slug: userlens-events-api
artifact_total: 8
collections:
- collection_type: open
  name: Userlens Events API
  slug: open-userlens-events-api
common:
- group: company
  title: ''
  type: Blog
  url: https://userlens.io/news
- group: company
  title: ''
  type: BlogRSS
  url: https://userlens.io/news/rss.xml
- group: other
  href: https://artifacts.apis.io/userlens/overlays/userlens-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/userlens-events-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/userlens/security/userlens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/userlens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://userlens.io
- group: docs
  title: ''
  type: Documentation
  url: https://userlens.gitbook.io/userlens-analytics
- group: docs
  title: ''
  type: APIReference
  url: https://userlens.gitbook.io/userlens-analytics/guides/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://userlens.gitbook.io/userlens-analytics/getting-started/http-api
- group: commercial
  title: ''
  type: Pricing
  url: https://userlens.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://userlens.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.userlens.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://userlens.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://userlens.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wudpecker
- group: agent
  href: https://artifacts.apis.io/userlens/llms/userlens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/userlens-llms.txt
- group: build
  href: https://artifacts.apis.io/userlens/packages/userlens-packages.yml
  title: ''
  type: Packages
  url: packages/userlens-packages.yml
- group: build
  href: https://artifacts.apis.io/userlens/packages/userlens-packages.yml
  title: ''
  type: SDKs
  url: packages/userlens-packages.yml
- group: agent
  href: https://artifacts.apis.io/userlens/well-known/userlens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/userlens-well-known.yml
- group: agent
  href: https://artifacts.apis.io/userlens/mcp/userlens-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/userlens-mcp.yml
- group: design
  href: https://artifacts.apis.io/userlens/conformance/userlens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/userlens-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://userlens.io/llms.txt
- group: design
  href: https://artifacts.apis.io/userlens/errors/userlens-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/userlens-problem-types.yml
- group: design
  href: https://artifacts.apis.io/userlens/lifecycle/userlens-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/userlens-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/userlens/authentication/userlens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/userlens-authentication.yml
- group: design
  href: https://artifacts.apis.io/userlens/conventions/userlens-conventions.yml
  title: ''
  type: Conventions
  url: conventions/userlens-conventions.yml
- group: design
  href: https://artifacts.apis.io/userlens/data-model/userlens-data-model.yml
  title: ''
  type: DataModel
  url: data-model/userlens-data-model.yml
- group: agent
  href: https://artifacts.apis.io/userlens/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/userlens/terms/userlens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/userlens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/userlens/privacy/userlens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/userlens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/userlens/eligibility/userlens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/userlens-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/userlens/ai-preferences/userlens-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/userlens-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/userlens/data-license/userlens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/userlens-data-license.yml
created: '2026-07-17'
description: Userlens is an AI-native customer success platform for B2B SaaS that deploys LLM-powered agents to monitor every customer account, predict churn from actual product usage, and surface expansion opportunities. It ingests product analytics, CRM data, and business context for AI health scores, account-level analytics, and proactive alerts, and exposes a Write-Code-authenticated Events API (identify, group, track, and batched SDK event forwarding) plus JavaScript SDKs for instrumentation. Founded in 2025 (Y Combinator Spring 2026 batch), based in San Francisco and Helsinki.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/userlens.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 4 tools listed. A candidate, not confirmed as published by the provider.
  name: Userlens MCP Server
  slug: userlens
modified: '2026-10-06'
name: Userlens
nav: Providers
network: true
overview: 'Userlens publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Events API. Tagged areas include Company, Customer Success, Product Analytics, AI Agents, and Churn Prediction.


  The Userlens catalog on APIs.io includes 1 Spectral governance ruleset.


  Userlens'' developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, authentication, and 26 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Userlens API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: userlens-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 16.7
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/userlens/userlens-2026-09-02T165238.png
security:
- kind: authentication
  name: Userlens Authentication
  slug: userlens-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Userlens Domain Security
  slug: userlens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Instrument a user lifecycle in Userlens
  slug: userlens-instrument-user-lifecycle
  url: https://artifacts.apis.io/userlens/skills/userlens-instrument-user-lifecycle.md
- name: Forward Userlens SDK events through a backend proxy
  slug: userlens-proxy-sdk-events
  url: https://artifacts.apis.io/userlens/skills/userlens-proxy-sdk-events.md
slug: userlens
tags:
- Company
- Customer Success
- Product Analytics
- AI Agents
- Churn Prediction
- Event Tracking
- B2B SaaS
- Account Intelligence
website: https://userlens.io
---
