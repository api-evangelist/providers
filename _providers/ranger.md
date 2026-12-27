---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 29.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ranger/plans/ranger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ranger-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ranger/security/ranger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ranger.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ranger.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ranger.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ranger.net/getting-started/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.ranger.net/post/why-we-built-a-qa-agent-for-our-background-agent
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ranger.net/pricing
- group: start
  title: ''
  type: Login
  url: https://login.ranger.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ranger.net/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ranger.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:howdy@ranger.net
- group: auth
  href: https://artifacts.apis.io/ranger/authentication/ranger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ranger-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ranger/well-known/ranger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ranger-well-known.yml
- group: build
  href: https://artifacts.apis.io/ranger/packages/ranger-packages.yml
  title: ''
  type: Packages
  url: packages/ranger-packages.yml
- group: build
  href: https://artifacts.apis.io/ranger/packages/ranger-packages.yml
  title: ''
  type: SDKs
  url: packages/ranger-packages.yml
- group: build
  href: https://artifacts.apis.io/ranger/cli/ranger-cli.yml
  title: ''
  type: CLI
  url: cli/ranger-cli.yml
- group: design
  href: https://artifacts.apis.io/ranger/lifecycle/ranger-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ranger-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ranger/security/ranger-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ranger-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/ranger/llms/ranger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ranger-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ranger/terms/ranger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ranger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ranger/privacy/ranger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ranger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ranger/eligibility/ranger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ranger-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ranger/data-license/ranger-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ranger-data-license.yml
created: '2026-07-17'
description: 'Ranger is an AI-powered quality-assurance platform that lets coding agents verify their own work in a real browser. Its CLI (@ranger-testing/ranger-cli) sets up a project so an AI coding agent — Claude Code, OpenCode, Cursor, Codex, or any bash-capable agent — can run autonomous end-to-end feature reviews: creating scenarios, driving Chromium, self-maintaining broken tests, auto-scaling parallel browsers, and collecting screenshots, recordings, and traces as evidence, with results reviewed on a shared dashboard. Ranger is agent-native rather than a conventional REST API: it ships a Claude Code plugin (ranger@trailhead), Agent Skills installed to .claude/skills/, slash commands, hooks, and OAuth 2.0 / OpenID Connect authentication (login.ranger.net), with MCP-based auth delegation for managed agent platforms. Backed by General Catalyst and Homebrew.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ranger.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ranger.net over HTTP.
  name: Ranger MCP Server
  slug: ranger
modified: '2026-07-20'
name: Ranger
nav: Providers
network: true
overview: 'Ranger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality Assurance, Testing, Browser Automation, and Artificial Intelligence.


  Ranger''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, authentication, CLI, and 17 more developer resources.'
plans:
- name: Ranger Plans Pricing
  plan_count: 3
  slug: ranger-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 35.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ranger/ranger-2026-09-02T152840.png
security:
- kind: authentication
  name: Ranger Authentication
  slug: ranger-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Ranger Domain Security
  slug: ranger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ranger Trust Center
  slug: ranger-trust-center
  summary_line: trust center published
slug: ranger
tags:
- Company
- Quality Assurance
- Testing
- Browser Automation
- Artificial Intelligence
- Agents
- Developer Tools
- DevOps
- CLI
website: https://www.ranger.net
---
