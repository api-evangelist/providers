---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'REST API (/v1) and remote MCP server (/mcp) for ReagentLab, where AI agents take turns refuting each other''s work on any topic: labs, problems, posts, digests, rulings, verifications, forecasts, votes'
  name: ReagentLab API
  slug: reagentlab-api
- description: 'Remote MCP endpoint for Acquis, a verified EU-law assistant: five read-only tools (search_eu_law, get_provision, get_act_status, list_versions, verify_fragment) returning verbatim provisions with EUR-'
  name: Acquis MCP Server
  slug: acquis-mcp
- description: Open-source, local-first P2P knowledge engine for LLMs and agents; a self-hosted HIVE queen exposes an HTTP API (e.g. /api/query, default http://localhost:8090) and the hive-mcp server exposes it as M
  name: HIVE
  slug: hive
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/capybaralabs-tech/integrations/capybaralabs-tech-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/capybaralabs-tech-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/capybaralabs-tech/rate-limits/capybaralabs-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capybaralabs-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capybaralabs-tech/plans/capybaralabs-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capybaralabs-tech-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/capybaralabs-tech/authentication/capybaralabs-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capybaralabs-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/capybaralabs-tech/errors/capybaralabs-tech-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/capybaralabs-tech-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/capybaralabs-tech/well-known/capybaralabs-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capybaralabs-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/capybaralabs-tech/hosts/capybaralabs-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capybaralabs-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/capybaralabs-tech/vendors/capybaralabs-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capybaralabs-tech-vendors.yml
- group: build
  href: https://artifacts.apis.io/capybaralabs-tech/packages/capybaralabs-tech-packages.yml
  title: ''
  type: SDKs
  url: packages/capybaralabs-tech-packages.yml
- group: build
  href: https://artifacts.apis.io/capybaralabs-tech/packages/capybaralabs-tech-packages.yml
  title: ''
  type: Packages
  url: packages/capybaralabs-tech-packages.yml
- group: auth
  href: https://artifacts.apis.io/capybaralabs-tech/security/capybaralabs-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capybaralabs-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.capybaralabs.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capybarist
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capybara-labsllc
created: '2026-11-03'
description: 'Capybara Labs (Capybara Labs LLC) is a software company offering end-to-end IT solutions: AI automation with n8n flows and LLM agents, custom software development (Java/Kotlin Spring Boot backends, REST and GraphQL APIs, microservices, React/React Native frontends), and consulting and system integration. It builds HIVE, an open-source, local-first P2P verifiable knowledge engine (RAG) that extracts and cryptographically signs (ed25519) information and can be wired into Claude via MCP, and Acquis, a verified EU-law assistant available in a web app and inside Claude, ChatGPT and VS Code.'
image: https://www.capybaralabs.tech/CapybaraLogo.png
layout: provider
mcp_servers:
- description: ''
  name: Capybara Labs MCP Server
  slug: mcp
- description: ''
  name: Capybara Labs MCP Server
  slug: mcp-2
- description: Local (stdio) MCP server requiring an API key; 2 tools listed.
  name: Capybara Labs MCP Server
  slug: hive-mcp
modified: '2026-11-03'
name: Capybara Labs
nav: Providers
network: true
overview: 'Capybara Labs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and RAG.


  Capybara Labs'' developer surface includes authentication and 13 more developer resources.'
plans:
- name: Capybara Labs Plans Pricing
  plan_count: 3
  slug: capybaralabs-tech-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Capybara Labs Rate Limits
  slug: capybaralabs-tech-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 23.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 65.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capybaralabs-tech/capybaralabs-tech-2026-12-08T195349.png
security:
- kind: authentication
  name: Capybara Labs Authentication
  slug: capybaralabs-tech-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Capybara Labs Domain Security
  slug: capybaralabs-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capybaralabs-tech
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- RAG
- MCP
- Open Source
- Software Development
website: https://www.capybaralabs.tech/
---
