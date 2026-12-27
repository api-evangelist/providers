---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://niteshift.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.niteshift.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.niteshift.dev
- group: start
  title: ''
  type: Quickstart
  url: https://docs.niteshift.dev/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://niteshift.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://niteshift.dev/blog
- group: start
  title: ''
  type: Login
  url: https://niteshift.dev/login
- group: operate
  title: ''
  type: Support
  url: https://niteshift.dev/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://niteshift.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://niteshift.dev/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://niteshift.dev/changelog
- group: operate
  href: https://artifacts.apis.io/niteshift/changelog/niteshift-changelog.yml
  title: Niteshift Changelog (artifact)
  type: ChangeLog
  url: changelog/niteshift-changelog.yml
- group: agent
  href: https://artifacts.apis.io/niteshift/llms/niteshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/niteshift-llms.txt
- group: agent
  href: https://artifacts.apis.io/niteshift/well-known/niteshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/niteshift-well-known.yml
- group: auth
  href: https://artifacts.apis.io/niteshift/authentication/niteshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/niteshift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/niteshift/scopes/niteshift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/niteshift-scopes.yml
- group: agent
  href: https://artifacts.apis.io/niteshift/mcp/niteshift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/niteshift-mcp.yml
- group: auth
  href: https://artifacts.apis.io/niteshift/security/niteshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niteshift-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/niteshift/terms/niteshift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/niteshift-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/niteshift/privacy/niteshift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/niteshift-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/niteshift/eligibility/niteshift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/niteshift-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/niteshift/ai-preferences/niteshift-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/niteshift-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/niteshift/data-license/niteshift-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/niteshift-data-license.yml
created: '2026-07-17'
description: Niteshift is the full-stack cloud for coding agents. Engineering teams define their dev environment, tools, and policies once, then run frontier or open-source coding agents (Claude Code, Codex, Cursor, OpenCode, Pi) inside fully configured, isolated cloud environments that provision databases, auth, workers, and seeded data, then verify changes with tests, browser checks, and CI before opening a PR. Tasks are triggered and observed from GitHub, Linear, and Slack, extended via the Model Context Protocol, and billed as usage-based active agent time. Founded 2026 by Datadog veterans Sajid Mehmood and Conor Branagan; seed-funded by Greylock.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/niteshift.png
layout: provider
mcp_servers:
- description: ''
  name: Niteshift MCP Server
  slug: niteshift
modified: '2026-07-20'
name: Niteshift
nav: Providers
network: true
overview: 'Niteshift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Coding Agents, AI Agents, and Developer Tools.


  Niteshift''s developer surface includes documentation, quickstart, pricing, engineering blog, support, changelog, authentication, and 16 more developer resources.'
random_paper: 14
scopes:
- name: Niteshift Scopes
  scope_count: 4
  slug: niteshift-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 27.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/niteshift/niteshift-2026-08-07T185339.png
security:
- kind: authentication
  name: Niteshift Authentication
  slug: niteshift-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Niteshift Domain Security
  slug: niteshift-domain-security
  summary_line: TLSv1.3 · DMARC
slug: niteshift
tags:
- Company
- Infrastructure
- Coding Agents
- AI Agents
- Developer Tools
- Cloud Development Environments
- DevOps
- Automation
website: https://niteshift.dev/
---
