---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: three_quarters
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public remote MCP server (streamable HTTP, no authentication) that serves the official projectroom platform guides in Korean and English: search_guides finds guides and get_guide returns one in full, '
  name: Projectroom Platform Guides MCP
  slug: platform-guides-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/projectroom-io/rate-limits/projectroom-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/projectroom-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/projectroom-io/plans/projectroom-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/projectroom-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/projectroom-io/cli/projectroom-io-cli.yml
  title: ''
  type: CLI
  url: cli/projectroom-io-cli.yml
- group: design
  href: https://artifacts.apis.io/projectroom-io/conventions/projectroom-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/projectroom-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/projectroom-io/llms/projectroom-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectroom-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/projectroom-io/well-known/projectroom-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/projectroom-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/projectroom-io/hosts/projectroom-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/projectroom-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/projectroom-io/vendors/projectroom-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/projectroom-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/projectroom-io/packages/projectroom-io-packages.yml
  title: ''
  type: Packages
  url: packages/projectroom-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.projectroom.io/sdk
- group: company
  title: ''
  type: Website
  url: https://www.projectroom.io/
- group: auth
  href: https://artifacts.apis.io/projectroom-io/security/projectroom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectroom-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.projectroom.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.projectroom.io/ai-guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.projectroom.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.projectroom.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.projectroom.io/contact
- group: start
  title: ''
  type: Login
  url: https://www.projectroom.io/app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectroom-platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.projectroom.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.projectroom.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.projectroom.io/legal/privacy?lang=en
- group: other
  title: ''
  type: Subprocessors
  url: https://www.projectroom.io/legal/privacy?lang=en
- group: other
  title: ''
  type: DataResidency
  url: https://www.projectroom.io/legal/privacy?lang=en
created: '2026-12-25'
description: projectroom, operated by CloudQuest Inc. (클라우드퀘스트 주식회사, Seoul), is a serverless web application development platform built on AWS Lambda, currently in Technical Preview. Developers and AI coding agents build UI, API and batch modules in JavaScript, Java, Go or Rust inside the official Workspace Dev Container, use shared platform Providers (KV, database, file, Excel, HTTP, crypto, email) through language SDKs, and move builds from development through STG verification to production with the projectroom CLI and web console. It publishes an llms.txt and a public, unauthenticated, read-only MCP server that serves its platform guides to AI agents.
layout: provider
mcp_servers:
- description: Remote MCP server at www.projectroom.io; 2 tools listed.
  name: Projectroom Platform Guides MCP
  slug: io-projectroom-platform-guides
modified: '2026-12-25'
name: projectroom
nav: Providers
network: true
overview: 'projectroom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Serverless, AWS Lambda, Developer Platform, and Low-Code.


  projectroom''s developer surface includes CLI, documentation, getting-started guide, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: projectroom Plans Pricing
  plan_count: 2
  slug: projectroom-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: projectroom Rate Limits
  slug: projectroom-io-rate-limits
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: projectroom Domain Security
  slug: projectroom-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: projectroom-io
tags:
- Company
- Serverless
- AWS Lambda
- Developer Platform
- Low-Code
- MCP
- AI Coding
- South Korea
website: https://www.projectroom.io/
---
