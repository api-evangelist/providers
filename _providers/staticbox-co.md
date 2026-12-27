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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: StaticBox Agentic Access
  operation_count: 5
  slug: staticbox-co-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://staticbox.co
  baseurl_source: declared
  description: 'Billing operations from the StaticBox OpenAPI (https://staticbox.co/openapi.json): card checkout (POST /api/billing/checkout) and x402 payments in Base USDC for a six-day pass (GET /api/billing/pass) '
  name: StaticBox Billing API
  slug: staticbox-co-billing-api
- baseURL: https://staticbox.co
  baseurl_source: declared
  description: 'Browser operation from the StaticBox OpenAPI (https://staticbox.co/openapi.json): open a page in the persistent hosted Chrome box with POST /api/browser/navigate, authenticated with an Authorization B'
  name: StaticBox Browser API
  slug: staticbox-co-browser-api
- baseURL: https://staticbox.co
  baseurl_source: declared
  description: 'Start operation from the StaticBox OpenAPI (https://staticbox.co/openapi.json): POST /api/start begins a free trial without sign-up and returns an api_key and a box.'
  name: StaticBox Start API
  slug: staticbox-co-start-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/staticbox-co/overlays/staticbox-co-billing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/staticbox-co-billing-api-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/staticbox-co/rate-limits/staticbox-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/staticbox-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/staticbox-co/plans/staticbox-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/staticbox-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/vocabulary/staticbox-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/staticbox-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/staticbox-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/staticbox-co/cli/staticbox-co-cli.yml
  title: ''
  type: CLI
  url: cli/staticbox-co-cli.yml
- group: operate
  href: https://artifacts.apis.io/staticbox-co/changelog/staticbox-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/staticbox-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/conventions/staticbox-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/staticbox-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/staticbox-co/security/staticbox-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/staticbox-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/staticbox-co/scopes/staticbox-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/staticbox-co-scopes.yml
- group: build
  href: https://artifacts.apis.io/staticbox-co/mcp/staticbox-co-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/staticbox-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/staticbox-co/mcp/staticbox-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/staticbox-co-mcp.yml
- group: build
  href: https://artifacts.apis.io/staticbox-co/integrations/staticbox-co-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/staticbox-co-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/staticbox-co/packages/staticbox-co-packages.yml
  title: ''
  type: SDKs
  url: packages/staticbox-co-packages.yml
- group: build
  href: https://artifacts.apis.io/staticbox-co/packages/staticbox-co-packages.yml
  title: ''
  type: Packages
  url: packages/staticbox-co-packages.yml
- group: agent
  href: https://artifacts.apis.io/staticbox-co/agentic-access/staticbox-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/staticbox-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/rules/staticbox-co-rules.yml
  title: ''
  type: Spectral
  url: rules/staticbox-co-rules.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/errors/staticbox-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/staticbox-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/conformance/staticbox-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staticbox-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staticbox-co/llms/staticbox-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staticbox-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/staticbox-co/well-known/staticbox-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staticbox-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/staticbox-co/hosts/staticbox-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/staticbox-co-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://staticbox.co/signin
- group: auth
  href: https://artifacts.apis.io/staticbox-co/authentication/staticbox-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/staticbox-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/staticbox-co/security/staticbox-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staticbox-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staticbox.co
- group: docs
  title: ''
  type: Documentation
  url: https://staticbox.co/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staticbox.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://staticbox.co/terms
- group: auth
  title: ''
  type: Security
  url: https://staticbox.co/security
- group: docs
  title: ''
  type: APIReference
  url: https://staticbox.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://staticbox.co/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/staticbox-co
- group: build
  title: ''
  type: Postman
  url: https://github.com/staticbox-co/staticbox/blob/main/examples/postman/staticbox.postman_collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://staticbox.co/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://staticbox.co/privacy
created: '2026-12-10'
description: StaticBox provides a persistent, cloud‑hosted Chrome browser that agents can use to access websites without being blocked as bots. It offers a real Chrome instance with a real US home IP, enabling AI agents to retrieve pages, screenshots, and interact with sites that normally require a logged‑in user. The service includes a simple API key authentication, a free 7‑day trial, and a low‑cost monthly plan. StaticBox aims to simplify web automation for AI agents, supporting multiple MCP clients and integration with popular AI tools.
image: https://staticbox.co/static/img/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at staticbox.co over streamable HTTP requiring OAuth; 30 tools listed.
  name: StaticBox MCP Server
  slug: co-staticbox-browser
modified: '2026-12-24'
name: StaticBox
nav: Providers
network: true
overview: 'StaticBox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Billing API, Browser API, and Start API. Tagged areas include Company, Browser, Automation, AI Agents, and Cloud.


  The StaticBox catalog on APIs.io includes 1 Spectral governance ruleset.


  StaticBox''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, and 30 more developer resources.'
plans:
- name: StaticBox Plans Pricing
  plan_count: 5
  slug: staticbox-co-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: StaticBox Rate Limits
  slug: staticbox-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: StaticBox API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: staticbox-co-rules
scopes:
- name: StaticBox Scopes
  scope_count: 2
  slug: staticbox-co-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.5
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 52.4
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StaticBox Authentication
  slug: staticbox-co-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: StaticBox Domain Security
  slug: staticbox-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StaticBox Vulnerability Disclosure
  slug: staticbox-co-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: staticbox
  slug: staticbox-co-browser
  url: https://artifacts.apis.io/staticbox-co/skills/staticbox-co-browser.md
- name: staticbox-staging-checks
  slug: staticbox-co-staging-checks
  url: https://artifacts.apis.io/staticbox-co/skills/staticbox-co-staging-checks.md
slug: staticbox-co
tags:
- Company
- Browser
- Automation
- AI Agents
- Cloud
website: https://staticbox.co
---
