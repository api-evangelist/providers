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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://deepjudge.ai
- group: company
  title: ''
  type: Blog
  url: https://www.deepjudge.ai/blog
- group: auth
  title: ''
  type: Security
  url: https://www.deepjudge.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.deepjudge.ai/security
- group: auth
  href: https://artifacts.apis.io/deepjudge/security/deepjudge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deepjudge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deepjudge/security/deepjudge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepjudge-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepjudge.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deepjudge.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepjudge-ai
- group: commercial
  href: https://artifacts.apis.io/deepjudge/terms/deepjudge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepjudge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepjudge/privacy/deepjudge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepjudge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepjudge/compliance/deepjudge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deepjudge-compliance.yml
- group: other
  href: https://artifacts.apis.io/deepjudge/eligibility/deepjudge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepjudge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepjudge/ai-preferences/deepjudge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepjudge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepjudge/data-license/deepjudge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepjudge-data-license.yml
created: '2026-07-17'
description: DeepJudge is an AI-powered legal knowledge search and intelligence platform for law firms and in-house legal teams, founded by ex-Google search engineers and legaltech veterans. It unifies scattered institutional knowledge across document management systems, SharePoint, HighQ, OneDrive, email, and intranets into a single governed, permission-aware search layer, then layers LLM-agnostic AI agents and workflow automation on top. Products include DeepJudge Knowledge Search, AI Workflows, Negotiation Intelligence, Multi-Document Chat, Matter & Client Overview, and SuperSearch for cross-matter analysis. The platform can be hosted in DeepJudge's cloud, the customer's cloud, or on premises, supports Model Context Protocol (MCP) for governed AI access to firm knowledge, and does not train on customer data. DeepJudge is SOC 2 Type II and ISO 27001 certified.
image: https://cdn.prod.website-files.com/67bdd03200678df04ba07593/67d45178862f7a080de6a4d2_Open%20Graph%20Image%20from%20TinyPNG.jpg
layout: provider
modified: '2026-07-18'
name: Deepjudge
nav: Providers
network: true
overview: 'Deepjudge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Legal AI, Knowledge Management, and Enterprise Search.


  Deepjudge''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepjudge/deepjudge-2026-07-25T211553.png
security:
- kind: domain-security
  name: Deepjudge Domain Security
  slug: deepjudge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Deepjudge Trust Center
  slug: deepjudge-trust-center
  summary_line: SOC 2, ISO 27001
slug: deepjudge
tags:
- Company
- Legal Tech
- Legal AI
- Knowledge Management
- Enterprise Search
- AI Agents
- Document Intelligence
- MCP
website: https://deepjudge.ai
---
