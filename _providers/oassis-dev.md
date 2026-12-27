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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Oassis Agentic Access
  operation_count: 74
  slug: oassis-dev-agentic-access
  summary_line: 74 operations · 32 acting
api_count: 2
apis:
- baseURL: https://api.oassis.dev
  baseurl_source: declared
  description: Shared API-key credits.
  name: Oassis Account API
  slug: oassis-dev-account-api
- baseURL: https://api.oassis.dev
  baseurl_source: declared
  description: 'Scheduled monitoring services: /agents/v1. Currently free with an API key; not MCP tools.'
  name: Oassis Agents API
  slug: oassis-dev-agents-api
- baseURL: https://api.oassis.dev
  baseurl_source: declared
  description: Descriptions and challenges; these do not execute tools.
  name: Oassis Discovery API
  slug: oassis-dev-discovery-api
- baseURL: https://api.oassis.dev
  baseurl_source: declared
  description: 'Asynchronous batch extraction, crawling and research: /tasks/v1. Separate start, status and cancellation operations.'
  name: Oassis Web Tasks API
  slug: oassis-dev-web-tasks-api
- baseURL: https://api.oassis.dev
  baseurl_source: declared
  description: 'Individual operations: /web/v1.'
  name: Oassis Web Tools API
  slug: oassis-dev-web-tools-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/oassis-dev/capabilities/oassis-dev-capability-edges.yml
  title: Oassis Business Capability Map
  type: CapabilityMap
  url: capabilities/oassis-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oassis-dev/agentic-access/oassis-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oassis-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oassis-dev/plans/oassis-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oassis-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oassis-dev/rules/oassis-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/oassis-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/oassis-dev/vocabulary/oassis-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oassis-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oassis-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oassis-dev/conventions/oassis-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oassis-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/oassis-dev/conventions/oassis-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oassis-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oassis-dev/authentication/oassis-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oassis-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/oassis-dev/errors/oassis-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oassis-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oassis-dev/conformance/oassis-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oassis-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oassis-dev/llms/oassis-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oassis-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/oassis-dev/hosts/oassis-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oassis-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/oassis-dev/vendors/oassis-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oassis-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://oassis.dev/login
- group: auth
  href: https://artifacts.apis.io/oassis-dev/security/oassis-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oassis-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oassis.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://oassis.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.oassis.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://oassis.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oassis.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oassis.dev/terms
created: '2026-11-20'
description: Oassis provides a web scraping, crawling, browser automation and research API designed for AI agents. It offers synchronous Web Tools, asynchronous Web Tasks, and scheduled Agents to extract page content, discover URLs, search the web, and run browser‑based actions. The service can be used without an account or API key for limited trial operations, and supports multiple output formats such as markdown, HTML, JSON, PDF and screenshots. The production API base URL is https://api.oassis.dev, with endpoints like /web/v1/scrape, /web/v1/map and /web/v1/search.
image: https://oassis.dev/og-image.png
layout: provider
modified: '2026-11-20'
name: Oassis
nav: Providers
network: true
overview: 'Oassis publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Agents API, Discovery API, and 2 more. Tagged areas include Web Scraping, Browser Automation, AI Agents, and MCP.


  The Oassis catalog on APIs.io includes 1 Spectral governance ruleset.


  Oassis'' developer surface includes authentication, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Oassis Plans Pricing
  plan_count: 3
  slug: oassis-dev-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Oassis API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 4
  slug: oassis-dev-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Oassis Authentication
  slug: oassis-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oassis Domain Security
  slug: oassis-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: oassis-dev-create-price-watch
  slug: oassis-dev-create-price-watch
  url: https://artifacts.apis.io/oassis-dev/skills/oassis-dev-create-price-watch.md
- name: oassis-dev-start-research-task
  slug: oassis-dev-start-research-task
  url: https://artifacts.apis.io/oassis-dev/skills/oassis-dev-start-research-task.md
- name: oassis-dev-web-research
  slug: oassis-dev-web-research
  url: https://artifacts.apis.io/oassis-dev/skills/oassis-dev-web-research.md
- name: oassis-dev-web-scrape-session
  slug: oassis-dev-web-scrape-session
  url: https://artifacts.apis.io/oassis-dev/skills/oassis-dev-web-scrape-session.md
slug: oassis-dev
tags:
- Web Scraping
- Browser Automation
- AI Agents
- MCP
website: https://oassis.dev/
---
