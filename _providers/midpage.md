---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Midpage Agentic Access
  operation_count: 3
  slug: midpage-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (OAuth-authenticated) that gives AI assistants like Claude, ChatGPT, and Perplexity source-grounded legal research tools - search, findInOpinion, analyzeOpinion, a
  name: Midpage MCP Server
  slug: mcp
- baseURL: https://app.midpage.ai/api/v1
  baseurl_source: declared
  description: The Opinions API from Midpage — 1 operation(s) for opinions.
  name: Midpage Opinions API
  slug: midpage-opinions-api
- baseURL: https://app.midpage.ai/api/v1
  baseurl_source: declared
  description: The Search API from Midpage — 1 operation(s) for search.
  name: Midpage Search API
  slug: midpage-search-api
- baseURL: https://app.midpage.ai/api/v1
  baseurl_source: declared
  description: The User API from Midpage — 1 operation(s) for user.
  name: Midpage User API
  slug: midpage-user-api
artifact_total: 15
collections:
- collection_type: open
  name: Midpage Legal Database Opinions API
  slug: open-midpage-opinions-api
- collection_type: open
  name: Midpage Legal Database Opinions Search API
  slug: open-midpage-search-api
- collection_type: open
  name: Midpage Legal Database Opinions User API
  slug: open-midpage-user-api
- collection_type: open
  name: Midpage Legal Database API
  slug: open-midpage
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.midpage.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.midpage.ai/blog
- group: agent
  href: https://artifacts.apis.io/midpage/agentic-access/midpage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/midpage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/midpage/security/midpage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midpage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/midpage/authentication/midpage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/midpage-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/midpage
- group: company
  title: ''
  type: Website
  url: https://www.midpage.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://midpage-docs.apidocumentation.com/
- group: commercial
  href: https://artifacts.apis.io/midpage/plans/midpage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/midpage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/midpage/rate-limits/midpage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/midpage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/midpage/finops/midpage-finops.yml
  title: ''
  type: FinOps
  url: finops/midpage-finops.yml
created: '2026-06-21'
description: Midpage is an AI-powered legal research and drafting platform built on its own US legal database of millions of court opinions, statutes, and regulations spanning federal and state jurisdictions. Its developer products expose this corpus through a REST case-law API (semantic, keyword, and hybrid search; opinion retrieval; citator treatments), a Model Context Protocol (MCP) server for AI agents, and direct SQL read-replica access.
finops:
- has_sources: true
  method: generated
  name: Midpage Finops
  primary_unit: ''
  service_category: Legal Technology
  slug: midpage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/midpage.png
layout: provider
modified: '2026-10-06'
name: Midpage
nav: Providers
network: true
overview: 'Midpage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Opinions API, Search API, User API, and 1 more. Tagged areas include Legal, Case Law, Legal Research, Search, and Artificial Intelligence.


  The Midpage catalog on APIs.io includes 1 Spectral governance ruleset.


  Midpage''s developer surface includes pricing, engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: Midpage Plans Pricing
  plan_count: 2
  slug: midpage-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Midpage Rate Limits
  slug: midpage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Midpage API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: midpage-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 58.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/midpage/midpage-2026-08-07T172856.png
security:
- kind: authentication
  name: Midpage Authentication
  slug: midpage-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Midpage Domain Security
  slug: midpage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: midpage
tags:
- Legal
- Case Law
- Legal Research
- Search
- Artificial Intelligence
website: https://www.midpage.ai/
---
