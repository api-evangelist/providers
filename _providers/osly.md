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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The workflow list, detail and execution surface behind Osly, as documented by the company's own first-party TypeScript SDK. Two REST reads (GET /workflows, GET /workflows/{id}) authenticated with an X
  name: Osly Workflow API (PocketFlow)
  slug: osly-workflow-api-pocketflow
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/osly/security/osly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osly.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.alore.ai/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/HrZutaq46t
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osly-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/osly_ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Osly-AI
- group: company
  title: ''
  type: Blog
  url: https://blog.osly.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.osly.ai/rss/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Osly-AI/Pocketflow-SDK#readme
- group: build
  href: https://artifacts.apis.io/osly/packages/osly-packages.yml
  title: ''
  type: Packages
  url: packages/osly-packages.yml
- group: build
  href: https://artifacts.apis.io/osly/packages/osly-packages.yml
  title: ''
  type: SDKs
  url: packages/osly-packages.yml
- group: build
  href: https://artifacts.apis.io/osly/cli/osly-cli.yml
  title: ''
  type: CLI
  url: cli/osly-cli.yml
- group: auth
  href: https://artifacts.apis.io/osly/authentication/osly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osly-authentication.yml
- group: design
  href: https://artifacts.apis.io/osly/conventions/osly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osly-conventions.yml
- group: design
  href: https://artifacts.apis.io/osly/data-model/osly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osly-data-model.yml
- group: design
  href: https://artifacts.apis.io/osly/errors/osly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osly-problem-types.yml
- group: other
  href: https://artifacts.apis.io/osly/events/osly-workflow-events.yml
  title: ''
  type: EventCatalog
  url: events/osly-workflow-events.yml
- group: design
  href: https://artifacts.apis.io/osly/lifecycle/osly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osly-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/osly/rate-limits/osly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/osly/plans/osly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/osly/conformance/osly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osly/llms/osly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osly-llms.txt
created: '2026-07-17'
description: Osly is an AI workflow automation platform (a product of Alore AI) that lets startups and prosumers build N8N-based AI workflows from natural language, with no coding required. Users describe automations in plain English to generate email sequences, lead categorization and personalized outreach, spin up internal dashboard UIs, and connect 50+ apps including HubSpot, Salesforce, Google Drive, Notion, LinkedIn and Shopify. Osly was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. It publishes no developer portal, no API documentation and no OpenAPI; the only machine-readable description of its API is the company's own first-party TypeScript SDK in github.com/Osly-AI, which documents an X-API-Key REST surface plus a Socket.IO execution stream at api.pocketflow.ai — the company's prior brand domain, since pocketflow.ai redirects to osly.ai. As of 2026-08-14 every application and API host in the estate (app.osly.ai, api.osly.ai, api.pocketflow.ai,
  app.alore.ai) returns Cloudflare 522; only the marketing site and blog respond.
image: https://www.osly.ai/favicon.ico
layout: provider
modified: '2026-08-14'
name: Osly
nav: Providers
network: true
overview: 'Osly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workflow Automation, No-Code, and Agents.


  Osly''s developer surface includes signup flow, support, engineering blog, documentation, CLI, authentication, and 17 more developer resources.'
plans:
- name: Osly Plans Pricing
  plan_count: 0
  slug: osly-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Osly Rate Limits
  slug: osly-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 17.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 17.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/osly/osly-2026-08-07T191006.png
security:
- kind: authentication
  name: Osly Authentication
  slug: osly-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Osly Domain Security
  slug: osly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: osly
tags:
- Company
- Artificial Intelligence
- Workflow Automation
- No-Code
- Agents
- Lead Generation
- Productivity
- Integration
- Low-Code
website: https://osly.ai/
---
