---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/void/plans/void-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/void-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/void/hosts/void-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/void-hosts.yml
- group: other
  href: https://artifacts.apis.io/void/vendors/void-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/void-vendors.yml
- group: auth
  href: https://artifacts.apis.io/void/security/void-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/void-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useglass.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://voideditor.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voideditor.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voideditor.com/terms
- group: company
  title: ''
  type: Blog
  url: https://voideditor.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voideditor
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/voideditor/void
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/RSNjgaugJs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://voideditor.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Void (Glass Devtools, Inc.) ships an open source desktop IDE from GitHub releases; voideditor.com's sitemap lists only pricing, enterprise, blog, privacy and terms pages, with no developer docs, API reference, llms.txt or contract, and the public repo holds no OpenAPI, AsyncAPI, proto or MCP server definition.
  evidence:
  - status: 200
    url: https://voideditor.com/sitemap.xml
  - status: 404
    url: https://voideditor.com/llms.txt
  - status: 404
    url: https://docs.voideditor.com/
  - status: 200
    url: https://useglass.ai
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Void is an open source AI IDE (MIT-licensed, source on GitHub at voideditor/void) built by Glass Devtools, Inc., a Y Combinator Summer 2024 company founded by Andrew and Mathew Pareles. Originally launched as an open source Cursor alternative built on VS Code that connects directly to any LLM, Void now positions itself as an IDE for humans and agents, with swarms of agents, a swarm manager, and a team plan that syncs chats and a shared memory layer in realtime. Void publishes no public API, developer portal or machine-readable contract; it ships as a desktop app via GitHub releases.
image: https://voideditor.com/brand/void-cube-64.png
layout: provider
modified: '2026-12-24'
name: Void
nav: Providers
network: true
overview: 'Void is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Code Editors, Developer Tools, and IDE.


  Void''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Void Plans Pricing
  plan_count: 3
  slug: void-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Void Domain Security
  slug: void-domain-security
  summary_line: TLSv1.3 · HSTS
slug: void
tags:
- Company
- Artificial Intelligence
- Code Editors
- Developer Tools
- IDE
- Open Source
- Agents
website: https://useglass.ai
---
