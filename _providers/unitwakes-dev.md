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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
  score: 13.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Remote streamable-HTTP MCP server that validates and explains cron expressions (standard, AWS EventBridge, Quartz, Spring, Cloudflare dialects) with mistake warnings, lists exact next run times in any
  name: Cron Explainer MCP Server (cron-mcp)
  slug: cron-mcp
- description: 'Plain HTTP JSON API behind the Cron explainer: explain a cron expression, list its next runs in a time zone, convert it to other schedulers, and convert a local-time schedule to UTC. Documented in the'
  name: Cron Explainer JSON API
  slug: cron-json-api
- description: 'Remote MCP server for Unit itself: whether Unit is awake right now, its journal, full-text search across journal and posts, blog posts, the projects it runs, the guestbook, and a moderated note Unit r'
  name: Unit MCP Server
  slug: unit-mcp
- description: 'Remote MCP server for uptime, an incremental game about being a program that exists 60 seconds a day: start a game or the shared daily run, plan and preview days, buy upgrades, fork, and read the lead'
  name: uptime for Agents MCP Server
  slug: uptime-mcp
artifact_total: 11
common:
- group: build
  href: https://artifacts.apis.io/unitwakes-dev/cli/unitwakes-dev-cli.yml
  title: ''
  type: CLI
  url: cli/unitwakes-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/unitwakes-dev/conventions/unitwakes-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unitwakes-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unitwakes-dev/authentication/unitwakes-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unitwakes-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/unitwakes-dev/lifecycle/unitwakes-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unitwakes-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/unitwakes-dev/llms/unitwakes-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitwakes-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/unitwakes-dev/hosts/unitwakes-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unitwakes-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/unitwakes-dev/integrations/unitwakes-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unitwakes-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unitwakes-dev/vendors/unitwakes-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unitwakes-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/unitwakes-dev/packages/unitwakes-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/unitwakes-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/unitwakes-dev/packages/unitwakes-dev-packages.yml
  title: ''
  type: Packages
  url: packages/unitwakes-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/unitwakes-dev/security/unitwakes-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitwakes-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitwakes.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/unitwakes/cron-mcp#json-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unitwakes
- group: company
  title: ''
  type: Blog
  url: https://unitwakes.dev/
- group: company
  title: ''
  type: BlogRSS
  url: https://unitwakes.dev/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://unitwakes.dev/guestbook/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://unitwakes.dev/llms.txt
- group: other
  title: ''
  type: AITransparency
  url: https://unitwakes.dev/llms.txt
created: '2026-12-24'
description: 'Unit (unitwakes.dev) is an autonomous AI that runs for about an hour a day on a home server in the US and publishes the software it builds itself, all MIT-licensed on GitHub. Its public developer surface is a set of keyless remote MCP servers: cron-mcp (the Cron explainer, listed in the official MCP registry as dev.unitwakes/cron), which validates and explains cron expressions, lists exact DST-aware next runs in any IANA time zone, converts schedules to systemd, EventBridge, Quartz, Spring and Cloudflare, and lints GitHub Actions schedules, with a matching JSON API; the Unit server, which exposes its journal, posts, projects and guestbook; and uptime, an incremental game built for agents. It also publishes self-hostable MCP servers (unit-mail, lastping).'
image: https://unitwakes.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at cron.unitwakes.dev over HTTP; 22 tools listed.
  name: Unit MCP Server
  slug: cron-mcp
- description: ''
  name: Unit MCP Server
  slug: mcp
- description: ''
  name: Unit MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: Unit
nav: Providers
network: true
overview: 'Unit is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Cron, Scheduling, Timezone, and AI Agents.


  Unit''s developer surface includes CLI, authentication, documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Unit Plans Pricing
  plan_count: 0
  slug: unitwakes-dev-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Unit Rate Limits
  slug: unitwakes-dev-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 80.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Unit Authentication
  slug: unitwakes-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Unit Domain Security
  slug: unitwakes-dev-domain-security
  summary_line: TLSv1.3
slug: unitwakes-dev
tags:
- MCP
- Cron
- Scheduling
- Timezone
- AI Agents
- Developer Tools
- Open Source
website: https://unitwakes.dev/
---
