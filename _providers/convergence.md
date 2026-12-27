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
- group: other
  href: https://artifacts.apis.io/convergence/hosts/convergence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convergence-hosts.yml
- group: build
  href: https://artifacts.apis.io/convergence/integrations/convergence-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convergence-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convergence/vendors/convergence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convergence-vendors.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/convergence/security/convergence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convergence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convergence.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/convergence-ai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/convergence-ai/proxy-lite
- group: build
  href: https://artifacts.apis.io/convergence/packages/convergence-packages.yml
  title: ''
  type: Packages
  url: packages/convergence-packages.yml
- group: build
  href: https://artifacts.apis.io/convergence/packages/convergence-packages.yml
  title: ''
  type: SDKs
  url: packages/convergence-packages.yml
coverage:
  checked: '2026-11-25'
  detail: Convergence AI was absorbed into Salesforce Agentforce in 2025; convergence.ai answers 403 and the only live surface is the open-source convergence-ai GitHub org (proxy-lite, lm2, webgames) with no callable API, spec or MCP server.
  evidence:
  - status: 403
    url: https://convergence.ai/
  - status: 200
    url: https://github.com/convergence-ai
  reason: defunct
  state: none
created: '2026-07-17'
description: Convergence AI was a London-based artificial-intelligence startup founded in 2024 by Marvin Purtorab (CEO) and Andy Toulis (CTO) building Proxy, a personal AI agent designed to complete open-ended administrative and web-browsing tasks across domains. Its approach centered on long-term memory and continual learning via a new class of models it called Large Meta Learning Models (LMLM). Convergence raised a $12M pre-seed led by Balderton Capital with participation from Salesforce Ventures and Shopify Ventures, and was acquired by Salesforce in May 2025 to strengthen Agentforce. Its lasting public surface is the convergence-ai GitHub organization, which open-sourced proxy-lite (a mini open-weights web-browsing agent), the proxy-lite-3b vision-language model on Hugging Face, the LM2 memory-model paper repo, and the WebGames agent benchmark.
image: https://avatars.githubusercontent.com/u/168867344?v=4
layout: provider
modified: '2026-08-21'
name: Convergence AI
nav: Providers
network: true
overview: 'Convergence AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Machine Learning, and Browser Automation.


  Convergence AI''s developer surface includes documentation and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convergence/convergence-2026-07-25T210400.png
security:
- kind: domain-security
  name: Convergence AI Domain Security
  slug: convergence-domain-security
  summary_line: DNSSEC · DMARC
slug: convergence
tags:
- Company
- Artificial Intelligence
- AI Agents
- Machine Learning
- Browser Automation
- Open Weights
- Developer Tools
website: https://convergence.ai/
---
