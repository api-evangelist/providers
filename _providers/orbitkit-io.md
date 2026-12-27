---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.orbitkit.io/api
  baseurl_source: declared
  description: REST API for creating apps, editing their profile and privacy answers, configuring and deploying hosted app sites (privacy policy, support, data deletion, beta testing and terms pages), AASA and asset
  name: OrbitKit API
  slug: orbitkit-io-api
- description: 'Hosted remote Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Gemini CLI, VS Code, Grok and other MCP clients manage OrbitKit apps: edit pages and privacy answers, ch'
  name: OrbitKit MCP Server
  slug: orbitkit-io-mcp
artifact_total: 13
common:
- group: design
  title: ''
  type: Webhooks
  url: https://orbitkit.io/api/webhooks/
- group: operate
  href: https://artifacts.apis.io/orbitkit-io/rate-limits/orbitkit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbitkit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbitkit-io/plans/orbitkit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbitkit-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/rules/orbitkit-io-rules.yml
  title: ''
  type: Spectral
  url: rules/orbitkit-io-rules.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/vocabulary/orbitkit-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbitkit-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orbitkit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/orbitkit-io/cli/orbitkit-io-cli.yml
  title: ''
  type: CLI
  url: cli/orbitkit-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/orbitkit-io/changelog/orbitkit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orbitkit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/conventions/orbitkit-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/orbitkit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/conventions/orbitkit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orbitkit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orbitkit-io/authentication/orbitkit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbitkit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orbitkit-io/scopes/orbitkit-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orbitkit-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/errors/orbitkit-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbitkit-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/errors/orbitkit-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbitkit-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orbitkit-io/conformance/orbitkit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbitkit-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbitkit-io/llms/orbitkit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitkit-io-llms.txt
- group: build
  href: https://artifacts.apis.io/orbitkit-io/mcp/orbitkit-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/orbitkit-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orbitkit-io/mcp/orbitkit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orbitkit-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orbitkit-io/well-known/orbitkit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbitkit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbitkit-io/hosts/orbitkit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orbitkit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/orbitkit-io/integrations/orbitkit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orbitkit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orbitkit-io/vendors/orbitkit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orbitkit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/orbitkit-io/packages/orbitkit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/orbitkit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/orbitkit-io/packages/orbitkit-io-packages.yml
  title: ''
  type: Packages
  url: packages/orbitkit-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/orbitkit-io/security/orbitkit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitkit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitkit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://orbitkit.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://orbitkit.io/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://orbitkit.io/api/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://orbitkit.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://orbitkit.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://orbitkit.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbitkit.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbitkit.io/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://orbitkit.io/docs/whats-new/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OrbitKit-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://orbitkit.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://orbitkit.io/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://orbitkit.io/privacy/
created: '2026-12-25'
description: 'OrbitKit is app publishing infrastructure for iOS and Android developers. It generates and hosts the web pages and files the App Store and Google Play ask for: the privacy policy, support and account-deletion pages, App Privacy and Data safety answers, a beta testing page, a Terms of Use page, the PrivacyInfo.xcprivacy manifest, and the apple-app-site-association and assetlinks.json files behind Universal Links, App Links, App Clips, passkeys and Handoff, served on sites.orbitkit.io or a custom domain with automatic SSL. Everything is programmable through a REST API with bearer API keys, an official npm CLI, a GitHub Action, and a hosted remote MCP server with OAuth sign-in listed in the official MCP Registry.'
image: https://orbitkit.io/assets/brand/orbitkit-icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.orbitkit.io over streamable HTTP requiring OAuth; 46 tools listed.
  name: OrbitKit MCP Server
  slug: io-orbitkit-mcp
modified: '2026-12-25'
name: OrbitKit
nav: Providers
network: true
overview: 'OrbitKit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile App, App Store, Google Play, and Privacy.


  The OrbitKit catalog on APIs.io includes 1 Spectral governance ruleset.


  OrbitKit''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: OrbitKit Plans Pricing
  plan_count: 6
  slug: orbitkit-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 24
  name: OrbitKit Rate Limits
  slug: orbitkit-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: OrbitKit API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 11
  slug: orbitkit-io-rules
scopes:
- name: OrbitKit Scopes
  scope_count: 3
  slug: orbitkit-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 45.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 10.0
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OrbitKit Authentication
  slug: orbitkit-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OrbitKit Domain Security
  slug: orbitkit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: orbitkit-io-cancel-and-reactivate-subscription
  slug: orbitkit-io-cancel-and-reactivate-subscription
  url: https://artifacts.apis.io/orbitkit-io/skills/orbitkit-io-cancel-and-reactivate-subscription.md
- name: orbitkit-io-configure-universal-links
  slug: orbitkit-io-configure-universal-links
  url: https://artifacts.apis.io/orbitkit-io/skills/orbitkit-io-configure-universal-links.md
- name: orbitkit-io-create-and-deploy-app-site
  slug: orbitkit-io-create-and-deploy-app-site
  url: https://artifacts.apis.io/orbitkit-io/skills/orbitkit-io-create-and-deploy-app-site.md
- name: orbitkit-io-set-up-custom-domain
  slug: orbitkit-io-set-up-custom-domain
  url: https://artifacts.apis.io/orbitkit-io/skills/orbitkit-io-set-up-custom-domain.md
slug: orbitkit-io
tags:
- Company
- Mobile App
- App Store
- Google Play
- Privacy
- Compliance
- Hosting
- MCP
- Developer Tools
website: https://orbitkit.io/
---
