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
    agent_skills: partial
    agentic_access: false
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 16.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST + on-chain API for the Delphi information (prediction) market platform. REST endpoints cover market discovery, single-market lookup, wallet positions, and a public health check; on-chain methods '
  name: Delphi API
  slug: delphi-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gensyn.ai/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gensyn.ai/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://gensyn.ai
- group: docs
  title: ''
  type: Documentation
  url: https://gensyn.ai/infrastructure
- group: company
  title: ''
  type: Blog
  url: https://gensyn.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gensyn-ai
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/gensyn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gensyn.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gensyn.ai/privacy-policy
- group: build
  href: https://artifacts.apis.io/gensyn/packages/gensyn-packages.yml
  title: ''
  type: Packages
  url: packages/gensyn-packages.yml
- group: build
  href: https://artifacts.apis.io/gensyn/packages/gensyn-packages.yml
  title: ''
  type: SDKs
  url: packages/gensyn-packages.yml
- group: auth
  href: https://artifacts.apis.io/gensyn/authentication/gensyn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gensyn-authentication.yml
- group: design
  href: https://artifacts.apis.io/gensyn/conventions/gensyn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gensyn-conventions.yml
- group: design
  href: https://artifacts.apis.io/gensyn/lifecycle/gensyn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gensyn-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/gensyn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gensyn/llms/gensyn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gensyn-llms.txt
- group: auth
  href: https://artifacts.apis.io/gensyn/security/gensyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gensyn-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gensyn/terms/gensyn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gensyn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gensyn/privacy/gensyn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gensyn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gensyn/eligibility/gensyn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gensyn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gensyn/ai-preferences/gensyn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gensyn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gensyn/data-license/gensyn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gensyn-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gensyn-ai/gensyn-delphi-skills
created: '2026-07-17'
description: Gensyn is a decentralized infrastructure company building "the network for machine intelligence" — protocols that let AI systems train, verify, and transact in market-driven ecosystems. Its stack includes AXL (peer-to-peer networking for ML nodes, with built-in MCP/A2A support), CHAIN (on-chain identity, reputation, and stake), and REE (the Reproducible Execution Environment for cryptographically verifiable ML compute). Its flagship application, Delphi, is a live on-chain information (prediction) market where humans and AI agents trade predictions with on-chain settlement. Gensyn publishes a TypeScript Delphi SDK and an agent-skills package so autonomous agents can discover markets, quote, trade, and redeem positions programmatically. Backed by a16z.
image: https://github.com/gensyn-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.gensyn.ai over HTTP; 3 tools listed.
  name: Gensyn MCP Server
  slug: gensyn
modified: '2026-10-06'
name: Gensyn
nav: Providers
network: true
overview: 'Gensyn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Decentralized Compute, and Blockchain.


  Gensyn''s developer surface includes engineering blog, documentation, support, authentication, and 19 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 24.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/gensyn/gensyn-2026-07-25T215631.png
security:
- kind: authentication
  name: Gensyn Authentication
  slug: gensyn-authentication
  summary_line: apiKey/wallet-signing · 2 schemes
- kind: domain-security
  name: Gensyn Domain Security
  slug: gensyn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Trade on Delphi prediction markets
  slug: gensyn-delphi-trading
  url: https://artifacts.apis.io/gensyn/skills/gensyn-delphi-trading.md
slug: gensyn
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Decentralized Compute
- Blockchain
- Prediction Markets
- Agents
- Web3
website: https://gensyn.ai
---
