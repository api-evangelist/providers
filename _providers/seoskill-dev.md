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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Seoskill Dev Webhooks
  slug: seoskill-dev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/seoskill-dev/plans/seoskill-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoskill-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seoskill-dev/asyncapi/seoskill-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/seoskill-dev-webhooks.yml
- group: build
  href: https://artifacts.apis.io/seoskill-dev/cli/seoskill-dev-cli.yml
  title: ''
  type: CLI
  url: cli/seoskill-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/seoskill-dev/authentication/seoskill-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seoskill-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/seoskill-dev/llms/seoskill-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoskill-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/seoskill-dev/well-known/seoskill-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seoskill-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/seoskill-dev/hosts/seoskill-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoskill-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoskill-dev/vendors/seoskill-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoskill-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/seoskill-dev/packages/seoskill-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/seoskill-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/seoskill-dev/packages/seoskill-dev-packages.yml
  title: ''
  type: Packages
  url: packages/seoskill-dev-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://seoskill.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/seoskill-dev/security/seoskill-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoskill-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoskill.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://seoskill.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://seoskill.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://seoskill.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://seoskill.dev/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoskill.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoskill.dev/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://seoskill.dev/mcp
  - status: 200
    url: https://seoskill.dev/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: SEO Skill provides autonomous SEO and AI‑driven search tools that help SaaS and B2B teams discover keyword opportunities, monitor backlinks, audit site health, and integrate with Google Search Console, Google Analytics, Claude, ChatGPT and other AI assistants. The platform offers a hosted MCP, a CLI, and a suite of over 30 free tools for crawling, indexing checks, robots.txt validation, schema markup generation, and more. Paid plans include weekly site audits and advanced reporting. Founded by Ian Nuttall, SEO Skill aims to automate programmatic SEO and improve visibility in search engines.
image: https://seoskill.dev/index.png
layout: provider
modified: '2026-11-24'
name: SEO Skill
nav: Providers
network: true
overview: 'SEO Skill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Automation, Artificial Intelligence, Marketing, and Software-as-a-Service.


  The SEO Skill catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SEO Skill''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: SEO Skill Plans Pricing
  plan_count: 1
  slug: seoskill-dev-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 35.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SEO Skill Authentication
  slug: seoskill-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SEO Skill Domain Security
  slug: seoskill-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seoskill-dev
tags:
- SEO
- Automation
- Artificial Intelligence
- Marketing
- Software-as-a-Service
website: https://seoskill.dev/
---
