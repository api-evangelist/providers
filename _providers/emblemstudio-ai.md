---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) that connects a user''s own AI app to their Emblem Studio account: list sites and assets, read asset HTML/CSS, stats, purchase rates and anonymised survey sub'
  name: Emblem Studio MCP Server
  slug: emblem-studio-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/emblemstudio-ai/plans/emblemstudio-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emblemstudio-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emblemstudio-ai/changelog/emblemstudio-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emblemstudio-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/emblemstudio-ai/conventions/emblemstudio-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emblemstudio-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/emblemstudio-ai/authentication/emblemstudio-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emblemstudio-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/emblemstudio-ai/scopes/emblemstudio-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/emblemstudio-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://emblemstudio.ai/legal/terms
- group: design
  href: https://artifacts.apis.io/emblemstudio-ai/lifecycle/emblemstudio-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emblemstudio-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/emblemstudio-ai/llms/emblemstudio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emblemstudio-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/emblemstudio-ai/mcp/emblemstudio-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emblemstudio-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emblemstudio-ai/well-known/emblemstudio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emblemstudio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/emblemstudio-ai/hosts/emblemstudio-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emblemstudio-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/emblemstudio-ai/integrations/emblemstudio-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/emblemstudio-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/emblemstudio-ai/packages/emblemstudio-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/emblemstudio-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/emblemstudio-ai/packages/emblemstudio-ai-packages.yml
  title: ''
  type: Packages
  url: packages/emblemstudio-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://emblemstudio.ai/
- group: auth
  href: https://artifacts.apis.io/emblemstudio-ai/security/emblemstudio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emblemstudio-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://emblemstudio.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://emblemstudio.ai/#plans
- group: start
  title: ''
  type: SignUp
  url: https://emblemstudio.ai/signup
- group: start
  title: ''
  type: Login
  url: https://emblemstudio.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emblemstudio-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/emblemstudio-ai/emblem-studio-lite/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emblemstudio.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emblemstudio.ai/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://emblemstudio.ai/legal/cookies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://emblemstudio.ai/legal/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://emblemstudio.ai/legal/terms
created: '2026-12-24'
description: Emblem Studio is a lead-capture SaaS from SERENICHRON S.R.L. (Romania) for building popups, opt-in forms, ribbons, slide-ins, surveys and WooCommerce sales notifications in a site's own HTML/CSS, published with one script snippet or the free GPL Emblem Studio Lite WordPress plugin. Its developer surface is a hosted remote MCP server (streamable HTTP at emblemstudio.ai/mcp/strategist, OAuth 2.0 with PKCE and dynamic client registration, or a per-user bearer key) that lets a user's own AI read assets, stats and survey answers, build and edit assets, run A/B tests, schedule changes and restore revisions. Sign-ups route to Klaviyo, FunnelKit Automations or webhooks. The product is in a free beta.
image: https://emblemstudio.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at emblemstudio.ai requiring OAuth; 47 tools listed.
  name: 'Emblem Studio: popups and opt-in forms'
  slug: emblem-studio-popups-and-opt-in-forms
modified: '2026-12-24'
name: Emblem Studio
nav: Providers
network: true
overview: 'Emblem Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Popups, Opt-in Forms, Lead Capture, and A/B Testing.


  Emblem Studio''s developer surface includes changelog, authentication, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Emblem Studio Plans Pricing
  plan_count: 3
  slug: emblemstudio-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Emblem Studio Rate Limits
  slug: emblemstudio-ai-rate-limits
scopes:
- name: Emblem Studio Scopes
  scope_count: 1
  slug: emblemstudio-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 28.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Emblem Studio Authentication
  slug: emblemstudio-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Emblem Studio Domain Security
  slug: emblemstudio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emblemstudio-ai
tags:
- Company
- Popups
- Opt-in Forms
- Lead Capture
- A/B Testing
- Surveys
- Marketing
- WordPress
- MCP
website: https://emblemstudio.ai/
---
