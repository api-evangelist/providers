---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets AI coding agents run a static security scan of Next.js + Supabase code, obtain read-only catalog SQL for a live Supabase project, and check the resulting
  name: GuardLayer MCP Server
  slug: guardlayer-mcp-server
artifact_total: 7
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Achyuth072/kagelin/releases/tag/v1.51.1
- group: operate
  href: https://artifacts.apis.io/guardlayer-io/rate-limits/guardlayer-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guardlayer-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guardlayer-io/plans/guardlayer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guardlayer-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/guardlayer-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/guardlayer-io/conventions/guardlayer-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guardlayer-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/guardlayer-io/authentication/guardlayer-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guardlayer-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/guardlayer-io/llms/guardlayer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guardlayer-io-llms.txt
- group: other
  href: https://artifacts.apis.io/guardlayer-io/hosts/guardlayer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guardlayer-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/guardlayer-io/integrations/guardlayer-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/guardlayer-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/guardlayer-io/vendors/guardlayer-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guardlayer-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/guardlayer-io/packages/guardlayer-io-packages.yml
  title: ''
  type: SDKs
  url: packages/guardlayer-io-packages.yml
- group: build
  href: https://artifacts.apis.io/guardlayer-io/packages/guardlayer-io-packages.yml
  title: ''
  type: Packages
  url: packages/guardlayer-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/guardlayer-io/security/guardlayer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardlayer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guardlayer.io/
- group: company
  title: ''
  type: Blog
  url: https://www.guardlayer.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.guardlayer.io/checks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guardlayer.io/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guardlayer.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guardlayer.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solvionholdings
- group: start
  title: ''
  type: Login
  url: https://www.guardlayer.io/login
- group: other
  title: ''
  type: Subprocessors
  url: https://www.guardlayer.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.guardlayer.io/privacy
created: '2026-12-25'
description: GuardLayer is a static and live security scanner for Next.js + Supabase applications, operated by Solvion Solutions. It scans connected GitHub repositories on every push (or uploaded files) for exposed keys, missing Row Level Security, unprotected Server Actions and API routes, comments on pull requests and posts a pass/fail merge-gate check, and runs a read-only check of a live Supabase project. For AI coding agents it publishes a free, anonymous remote MCP server, a Claude Code plugin and skill, and a GitHub Action.
image: https://www.guardlayer.io/apple-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.guardlayer.io over streamable HTTP; 3 tools listed.
  name: GuardLayer MCP Server
  slug: guardlayer
modified: '2026-12-25'
name: GuardLayer
nav: Providers
network: true
overview: 'GuardLayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Static Analysis, Supabase, and Next.js.


  GuardLayer''s developer surface includes changelog, authentication, engineering blog, documentation, pricing, and 18 more developer resources.'
plans:
- name: GuardLayer Plans Pricing
  plan_count: 4
  slug: guardlayer-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: GuardLayer Rate Limits
  slug: guardlayer-io-rate-limits
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GuardLayer Authentication
  slug: guardlayer-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GuardLayer Domain Security
  slug: guardlayer-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: guardlayer
  slug: guardlayer-io-guardlayer
  url: https://artifacts.apis.io/guardlayer-io/skills/guardlayer-io-guardlayer.md
slug: guardlayer-io
tags:
- Company
- Security
- Static Analysis
- Supabase
- Next.js
- MCP
- Developer Tools
- Vulnerability Scanning
website: https://guardlayer.io/
---
