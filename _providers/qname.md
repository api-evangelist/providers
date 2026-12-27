---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: served
    cli: three_quarters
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Approval-gated REST API for WHOIS/RDAP lookups: GET /api/whois/{domain} (single), POST /api/whois/batch (batch), and GET /api/domain-traffic (traffic). Requires an admin-approved API key (qname_ prefi'
  name: QName AI WHOIS REST API
  slug: qname-ai-whois-rest-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://qname.ai/blog
- group: company
  title: ''
  type: Website
  url: https://qname.ai
- group: auth
  href: https://artifacts.apis.io/qname/security/qname-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qname-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qname.ai/cli
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QNameAI
- group: operate
  title: ''
  type: Roadmap
  url: https://qname.ai/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qname.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qname.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://qname.ai/contact
- group: start
  title: ''
  type: Login
  url: https://qname.ai/auth/login
- group: agent
  href: https://artifacts.apis.io/qname/llms/qname-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qname-llms.txt
- group: agent
  href: https://artifacts.apis.io/qname/skills/qname-cli.md
  title: ''
  type: AgentSkill
  url: skills/qname-cli.md
- group: build
  href: https://artifacts.apis.io/qname/packages/qname-packages.yml
  title: ''
  type: Packages
  url: packages/qname-packages.yml
- group: build
  href: https://artifacts.apis.io/qname/cli/qname-cli.yml
  title: ''
  type: CLI
  url: cli/qname-cli.yml
- group: auth
  href: https://artifacts.apis.io/qname/authentication/qname-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qname-authentication.yml
- group: design
  href: https://artifacts.apis.io/qname/conventions/qname-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qname-conventions.yml
- group: design
  href: https://artifacts.apis.io/qname/errors/qname-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qname-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qname/data-model/qname-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qname-data-model.yml
- group: agent
  href: https://artifacts.apis.io/qname/mcp/qname-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qname-mcp.yml
- group: operate
  href: https://artifacts.apis.io/qname/changelog/qname-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qname-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://qname.ai/changelog
- group: commercial
  href: https://artifacts.apis.io/qname/plans/qname-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qname-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qname/rate-limits/qname-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qname-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/qname/lifecycle/qname-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qname-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qname/conformance/qname-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qname-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/qname/terms/qname-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qname-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qname/privacy/qname-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qname-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qnameai/qname-cli
created: '2026-09-13'
description: QName AI (qname.ai) is a domain-research workspace whose WHOIS/RDAP capability is exposed programmatically through a small, approval-gated REST API and an agent-native CLI (@qname/cli). It offers authenticated single-domain and batch WHOIS/domain lookups plus a domain-traffic scope, consumable via the CLI, an installable Agent Skill, or direct REST calls.
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 3 tools listed. A candidate, not confirmed as published by the provider.
  name: QName AI WHOIS API MCP Server
  slug: qname-mcp-yml
modified: '2026-10-06'
name: QName AI WHOIS API
nav: Providers
network: true
overview: 'QName AI WHOIS API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include WHOIS, RDAP, Domain Search, Batch Lookup, and CLI.


  QName AI WHOIS API''s developer surface includes engineering blog, support, CLI, authentication, changelog, and 23 more developer resources.'
plans:
- name: QName AI WHOIS API Plans Pricing
  plan_count: 0
  slug: qname-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: QName AI WHOIS API Rate Limits
  slug: qname-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 27.8
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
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
screenshot: https://apis.io/screenshots/qname/qname-2026-10-11T112949.png
security:
- kind: authentication
  name: QName AI WHOIS API Authentication
  slug: qname-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: QName AI WHOIS API Domain Security
  slug: qname-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: qname-cli
  slug: qname-cli
  url: https://artifacts.apis.io/qname/skills/qname-cli.md
slug: qname
tags:
- WHOIS
- RDAP
- Domain Search
- Batch Lookup
- CLI
- Agent Tooling
- Agent Skills
- llms.txt
- Developer Tools
- Domain Intelligence
website: https://qname.ai
---
