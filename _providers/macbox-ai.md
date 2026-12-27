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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: macbox Agentic Access
  operation_count: 2
  slug: macbox-ai-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with OAuth sign-in that lets agents build, run and drive SwiftUI apps on a cloud Mac; the docs list 17 tools and state tools/list returns current schemas after author
  name: macbox hosted MCP server
  slug: macbox-hosted-mcp-server
- description: Free, read-only Streamable HTTP MCP server for inspecting public iPhone and Mac App Store listings; no sign-in or API key required.
  name: Macbox Explore MCP server
  slug: macbox-explore-mcp-server
- baseURL: https://api.macbox.build
  baseurl_source: declared
  description: The Billing Link API from macbox, for billing link.
  name: macbox Billing Link API
  slug: macbox-ai-billing-link-api
- baseURL: https://api.macbox.build
  baseurl_source: declared
  description: The Status API from macbox, for status.
  name: macbox Status API
  slug: macbox-ai-status-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/macbox-ai/agentic-access/macbox-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/macbox-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/macbox-ai/plans/macbox-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macbox-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/rules/macbox-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/macbox-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/macbox-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/macbox-ai/cli/macbox-ai-cli.yml
  title: ''
  type: CLI
  url: cli/macbox-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/conventions/macbox-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/macbox-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/conventions/macbox-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/macbox-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/macbox-ai/security/macbox-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/macbox-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macbox-ai/security/macbox-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/macbox-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macbox-ai/scopes/macbox-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/macbox-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/lifecycle/macbox-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/macbox-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/errors/macbox-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/macbox-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/errors/macbox-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/macbox-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/macbox-ai/conformance/macbox-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macbox-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/macbox-ai/overlays/macbox-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/macbox-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/macbox-ai/llms/macbox-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macbox-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/macbox-ai/mcp/macbox-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/macbox-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/macbox-ai/mcp/macbox-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/macbox-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/macbox-ai/well-known/macbox-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macbox-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/macbox-ai/hosts/macbox-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/macbox-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/macbox-ai/integrations/macbox-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/macbox-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/macbox-ai/vendors/macbox-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/macbox-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/macbox-ai/packages/macbox-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/macbox-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/macbox-ai/packages/macbox-ai-packages.yml
  title: ''
  type: Packages
  url: packages/macbox-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.macbox.build`
- group: auth
  href: https://artifacts.apis.io/macbox-ai/authentication/macbox-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macbox-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/macbox-ai/security/macbox-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macbox-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macbox.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://macbox.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://macbox.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://macbox.ai/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://macbox.ai/#pricing
- group: company
  title: ''
  type: Blog
  url: https://macbox.ai/guides/
- group: operate
  title: ''
  type: Support
  url: https://macbox.ai/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opslane
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macbox.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macbox.ai/privacy/
created: '2026-12-24'
description: macbox is a cloud Mac for coding agents, built by Opslane, Inc. (Y Combinator backed). It lets developers and agents such as Claude Code, Codex and Cursor build and test native iOS, React Native and Expo apps from Linux, Windows (WSL) or the cloud without owning a Mac. The agent runs Xcode and the iOS simulator on a remote Mac through the macbox CLI, an MCP server and an HTTP API, drives the app UI, captures screenshots, produces device builds and signs them for TestFlight, while the developer tries the running app in a browser.
image: https://macbox.ai/og.png
layout: provider
mcp_servers:
- description: 'macbox (Opslane, Inc.) documents three MCP surfaces: a hosted remote Streamable HTTP server with OAuth sign-in (17 documented tools for hosted SwiftUI projects, jobs and the cloud simulator), a local '
  name: macbox MCP servers
  slug: macbox-mcp-servers
modified: '2026-12-24'
name: macbox
nav: Providers
network: true
overview: 'macbox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing Link API, Status API, and 2 more. Tagged areas include Company, iOS, Mobile Development, Cloud Mac, and Coding Agents.


  The macbox catalog on APIs.io includes 1 Spectral governance ruleset.


  macbox''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: macbox Plans Pricing
  plan_count: 3
  slug: macbox-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: macbox Rate Limits
  slug: macbox-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: macbox API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: macbox-ai-rules
scopes:
- name: macbox Scopes
  scope_count: 1
  slug: macbox-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: macbox Authentication
  slug: macbox-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: macbox Domain Security
  slug: macbox-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: macbox Vulnerability Disclosure
  slug: macbox-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 6
skills:
- name: apple-test-triage
  slug: macbox-ai-apple-test-triage
  url: https://artifacts.apis.io/macbox-ai/skills/macbox-ai-apple-test-triage.md
- name: macbox-check-account-and-billing
  slug: macbox-ai-check-account-and-billing
  url: https://artifacts.apis.io/macbox-ai/skills/macbox-ai-check-account-and-billing.md
- name: ios-skills
  slug: macbox-ai-ios-skills
  url: https://artifacts.apis.io/macbox-ai/skills/macbox-ai-ios-skills.md
- name: macbox-explore
  slug: macbox-ai-macbox-explore
  url: https://artifacts.apis.io/macbox-ai/skills/macbox-ai-macbox-explore.md
- name: macbox
  slug: macbox-ai-macbox
  url: https://artifacts.apis.io/macbox-ai/skills/macbox-ai-macbox.md
- name: macos-skills
  slug: macbox-ai-macos-skills
  url: https://artifacts.apis.io/macbox-ai/skills/macbox-ai-macos-skills.md
slug: macbox-ai
tags:
- Company
- iOS
- Mobile Development
- Cloud Mac
- Coding Agents
- MCP
- Xcode
- Simulator
- Test Flight
- Developer Tools
website: https://macbox.ai/
---
