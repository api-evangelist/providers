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
- group: company
  title: ''
  type: Blog
  url: https://www.plural.ai/insights
- group: company
  title: ''
  type: Website
  url: https://www.plural.ai
- group: start
  title: ''
  type: Login
  url: https://app.plural.ai
- group: start
  title: ''
  type: SignUp
  url: https://www.plural.ai/book-a-demo.html
- group: operate
  title: ''
  type: Contact
  url: https://www.plural.ai/contact-us.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plural.notion.site/Terms-of-Use-228ade7fae2649ac94fb0cacdcdba410
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plural.notion.site/Terms-of-Use-228ade7fae2649ac94fb0cacdcdba410
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plural-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/pluralAI
- group: auth
  href: https://artifacts.apis.io/plural-ai/security/plural-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plural-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/plural-ai/llms/plural-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plural-ai-llms.txt
created: '2026-07-17'
description: Plural is an AI platform built for private markets professionals across private debt, private equity, and banking. Its AI agents ingest and analyze complex financial documents and data-room sources (documents, SharePoint, data rooms) to generate auditable, fully-referenced outputs — deal screeners, investment committee (IC) memos, term-sheet drafts, portfolio reports, and compliance documentation. Plural emphasizes EU data residency, end-to-end encryption, ISO 27001-aligned controls, and GDPR/DORA readiness, with no training on customer data. The company is backed by Speedinvest, Creative Destruction Lab, AI SEED, Innovate UK, and the European Commission. As of this enrichment pass no public developer API, SDK, or documentation surface is published; the product references MCP and agent integrations for private-markets workflows.
image: https://www.plural.ai/newhome/logos/plural.png
layout: provider
modified: '2026-10-06'
name: Plural Ai
nav: Providers
network: true
overview: 'Plural Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Private Markets, Private Equity, and Private Debt.


  Plural Ai''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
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
screenshot: https://apis.io/screenshots/plural-ai/plural-ai-2026-09-02T151538.png
security:
- kind: domain-security
  name: Plural Ai Domain Security
  slug: plural-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plural-ai
tags:
- Company
- Artificial Intelligence
- Private Markets
- Private Equity
- Private Debt
- Financial Services
- Document Analysis
- Agents
- MCP
website: https://www.plural.ai
---
