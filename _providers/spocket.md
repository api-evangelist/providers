---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - '{''url'': ''https://www.spocket.dev'', ''status'': 308, ''note'': ''declared website redirects to https://www.spockethosting.com/ — a different registrable domain (spocket.dev -> spockethosting.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted MCP server (Streamable HTTP) with ~20 tools for deploying and managing always-on apps. Uses OAuth 2.1 with PKCE and dynamic client registration; usable by any account holder from Claude Code, C
  name: Spocket MCP Server
  slug: spocket-mcp-server
- description: White-label reseller/provisioning REST API for hosting apps from a customer backend. OAuth2 client-credentials auth; endpoints for apps, power control, logs, sub-accounts and account. Gated behind the
  name: Spocket Platform REST API
  slug: spocket-platform-rest-api
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/spocket/security/spocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spocket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spocket.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.spocket.dev/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://www.spocket.dev/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.spocket.dev/documentation/platform-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spocket.dev/documentation/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:support@spocket.dev
- group: company
  title: ''
  type: Blog
  url: https://www.spocket.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spocket.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.spocket.dev/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spocket.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spocket.dev/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.spocket.dev/status
- group: design
  href: https://artifacts.apis.io/spocket/lifecycle/spocket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spocket-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/spocket/authentication/spocket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spocket-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spocket/scopes/spocket-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spocket-scopes.yml
- group: design
  href: https://artifacts.apis.io/spocket/conventions/spocket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spocket-conventions.yml
- group: design
  href: https://artifacts.apis.io/spocket/conventions/spocket-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spocket-conventions.yml
- group: design
  href: https://artifacts.apis.io/spocket/errors/spocket-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spocket-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spocket/conformance/spocket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spocket-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spocket/well-known/spocket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spocket-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spocket/llms/spocket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spocket-llms.txt
- group: design
  href: https://artifacts.apis.io/spocket/data-model/spocket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spocket-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/spocket/plans/spocket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spocket-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/spocket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-07'
description: Agent-native deployment/hosting platform. An AI coding agent ships a folder over MCP and it runs 24/7 with HTTPS URLs and custom domains. Supports Discord/Slack/Telegram/Twitch bots, web apps/APIs, static sites, scrapers, queue consumers and cron jobs on Node 22 and Python 3.11. No CLI, Dockerfile, or YAML.
finops:
- has_sources: true
  method: derived
  name: Spocket Finops
  primary_unit: app
  service_category: ''
  slug: spocket-finops
  template: false
image: https://www.spocket.dev/brand/spocket-wordmark.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.spocket.dev over HTTP; 20 tools listed.
  name: Spocket MCP Server
  slug: spocket
modified: '2026-08-09'
name: Spocket
nav: Providers
network: true
overview: 'Spocket is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform-as-a-Service, Application Hosting, Bot Hosting, Developer Tools, and Agent Infrastructure.


  Spocket''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Spocket Plans Pricing
  plan_count: 4
  slug: spocket-plans-pricing
random_paper: 1
scopes:
- name: Spocket Scopes
  scope_count: 5
  slug: spocket-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 18.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spocket/spocket-2026-09-02T160531.png
security:
- kind: authentication
  name: Spocket Authentication
  slug: spocket-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Spocket Domain Security
  slug: spocket-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Put a Spocket app on a custom domain
  slug: spocket-custom-domain
  url: https://artifacts.apis.io/spocket/skills/spocket-custom-domain.md
- name: Deploy an app to Spocket and verify it is healthy
  slug: spocket-deploy-and-verify
  url: https://artifacts.apis.io/spocket/skills/spocket-deploy-and-verify.md
- name: Diagnose a failing Spocket app and get it running again
  slug: spocket-diagnose-and-recover
  url: https://artifacts.apis.io/spocket/skills/spocket-diagnose-and-recover.md
- name: Provision hosting for your own customers over the Spocket Platform API
  slug: spocket-reseller-provisioning
  url: https://artifacts.apis.io/spocket/skills/spocket-reseller-provisioning.md
slug: spocket
tags:
- Platform-as-a-Service
- Application Hosting
- Bot Hosting
- Developer Tools
- Agent Infrastructure
- MCP
- Deployment
- Serverless
- Always on
website: https://www.spocket.dev
---
