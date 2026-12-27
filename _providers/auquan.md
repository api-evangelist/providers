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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.auquan.com/
- group: company
  title: ''
  type: About
  url: https://www.auquan.com/about
- group: company
  title: ''
  type: Blog
  url: https://insights.auquan.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://insights.auquan.com/rss.xml
- group: start
  title: ''
  type: Login
  url: https://engine.auquan.com/
- group: operate
  title: ''
  type: Support
  url: https://www.auquan.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auquan.com/privacy
- group: agent
  href: https://artifacts.apis.io/auquan/llms/auquan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auquan-llms.txt
- group: auth
  href: https://artifacts.apis.io/auquan/security/auquan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auquan-domain-security.yml
- group: other
  href: https://artifacts.apis.io/auquan/privacy/auquan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auquan-privacy-policy.yml
created: '2026-07-17'
description: Auquan builds production-grade, autonomous AI agents for institutional finance — agentic systems that convert messy, global, unstructured data (earnings calls, ESG disclosures, filings, news across 2M+ sources in 76 languages) into auditable, decision-ready intelligence and fully-formed deliverables such as credit memos, IC memos, portfolio-monitoring alerts, sustainability reports and LP reporting. Its RAG-powered agents cover 550,000+ companies and entities and complete end-to-end workflows autonomously for banks, asset managers, private credit, insurers and other institutional clients. Founded by Chandini Jain (CEO) and Shub Jain (CTO) with offices in New York and London, Auquan is used by 40% of the top 50 financial institutions (MetLife, T. Rowe Price, BC Partners) and was named a Gartner 2025 Cool Vendor in Agentic AI. The platform is demo/sales-gated and publishes no public self-service API or developer portal.
image: https://framerusercontent.com/assets/HFFhpbc5fK7uMKW6lVQTF7HuyGg.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.auquan.com over HTTP.
  name: Auquan MCP Server
  slug: auquan
modified: '2026-07-18'
name: Auquan
nav: Providers
network: true
overview: 'Auquan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Financial Services, and Fintech.


  Auquan''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auquan/auquan-2026-07-25T201731.png
security:
- kind: domain-security
  name: Auquan Domain Security
  slug: auquan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: auquan
tags:
- Company
- Artificial Intelligence
- AI Agents
- Financial Services
- Fintech
- Data Analytics
- Machine Learning
website: https://www.auquan.com/
---
