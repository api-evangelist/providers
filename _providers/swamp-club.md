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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Swamp Club Agentic Access
  operation_count: 24
  slug: swamp-club-agentic-access
  summary_line: 24 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: swamp serve is the self-hosted server in the Swamp CLI that exposes a WebSocket API for remote workflow and behavior execution, plus HTTP endpoints for health, readiness, cancelling running executions
  name: swamp serve API
  slug: swamp-serve
- baseURL: https://swamp-club.com/api/v1
  baseurl_source: declared
  description: The Collectives API from Swamp Club, for collectives.
  name: Swamp Club Collectives API
  slug: swamp-club-collectives-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/swamp-club/agentic-access/swamp-club-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swamp-club-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/swamp-club/rate-limits/swamp-club-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swamp-club-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swamp-club/plans/swamp-club-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swamp-club-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swamp-club/rules/swamp-club-rules.yml
  title: ''
  type: Spectral
  url: rules/swamp-club-rules.yml
- group: build
  href: https://artifacts.apis.io/swamp-club/cli/swamp-club-cli.yml
  title: ''
  type: CLI
  url: cli/swamp-club-cli.yml
- group: design
  href: https://artifacts.apis.io/swamp-club/conventions/swamp-club-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swamp-club-conventions.yml
- group: auth
  href: https://artifacts.apis.io/swamp-club/scopes/swamp-club-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/swamp-club-scopes.yml
- group: operate
  href: https://artifacts.apis.io/swamp-club/lifecycle/swamp-club-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/swamp-club-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swamp-club/lifecycle/swamp-club-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swamp-club-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swamp-club/errors/swamp-club-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swamp-club-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swamp-club/conformance/swamp-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swamp-club-conformance.yml
- group: other
  href: https://artifacts.apis.io/swamp-club/overlays/swamp-club-collective-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swamp-club-collective-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/swamp-club/well-known/swamp-club-git-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swamp-club-git-security.txt
- group: agent
  href: https://artifacts.apis.io/swamp-club/well-known/swamp-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swamp-club-well-known.yml
- group: other
  href: https://artifacts.apis.io/swamp-club/hosts/swamp-club-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swamp-club-hosts.yml
- group: build
  href: https://artifacts.apis.io/swamp-club/integrations/swamp-club-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swamp-club-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/swamp-club/packages/swamp-club-packages.yml
  title: ''
  type: SDKs
  url: packages/swamp-club-packages.yml
- group: build
  href: https://artifacts.apis.io/swamp-club/packages/swamp-club-packages.yml
  title: ''
  type: Packages
  url: packages/swamp-club-packages.yml
- group: auth
  href: https://artifacts.apis.io/swamp-club/authentication/swamp-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swamp-club-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://swamp-club.com
- group: auth
  href: https://artifacts.apis.io/swamp-club/security/swamp-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swamp-club-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://swamp-club.com/manual
- group: docs
  title: ''
  type: APIReference
  url: https://swamp-club.com/manual/reference/data
- group: start
  title: ''
  type: GettingStarted
  url: https://swamp-club.com/manual/how-to/install-swamp
- group: build
  title: ''
  type: Integrations
  url: https://swamp-club.com/integrations
- group: build
  title: ''
  type: Extensions
  url: https://swamp-club.com/extensions
- group: build
  title: ''
  type: SourceCode
  url: https://git.swamp-club.com/swamp-club/swamp
- group: company
  title: ''
  type: Blog
  url: https://swamp-club.com/feed
- group: other
  title: ''
  type: RSSFeed
  url: https://swamp-club.com/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://swamp-club.com/press
- group: other
  title: ''
  type: CaseStudies
  url: https://swamp-club.com/case-studies
- group: operate
  title: ''
  type: Roadmap
  url: https://swamp-club.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://swamp-club.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://swamp-club.com/signup
- group: start
  title: ''
  type: Login
  url: https://swamp-club.com/login
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/swamp-club
- group: operate
  title: ''
  type: Support
  url: mailto:support@swamp-club.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swamp-club.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swamp-club.com/privacy-policy
created: '2026-12-23'
description: 'Swamp Club (Elder Swamp Club, Inc.) builds Swamp, a behavior-centric AI automation platform: teams compose repeatable, deterministic behaviors instead of token-hungry agents, work with any agent harness and any API, and keep secrets in vaults. Swamp ships as an installable CLI with a public extension registry (Kubernetes, 1Password, S3/GCS datastores, Datadog, Slack and more), integrations such as GitHub, and a manual. It is free for solo use. The company was founded in February 2026 and is backed by Amplify Partners, Encoded Ventures and angel investors.'
image: https://swamp-club.com/og-image-v3.png
layout: provider
modified: '2026-12-23'
name: Swamp Club
nav: Providers
network: true
overview: 'Swamp Club publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Collectives API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Workflows.


  The Swamp Club catalog on APIs.io includes 1 Spectral governance ruleset.


  Swamp Club''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Swamp Club Plans Pricing
  plan_count: 4
  slug: swamp-club-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Swamp Club Rate Limits
  slug: swamp-club-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Swamp Club API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: swamp-club-rules
scopes:
- name: Swamp Club Scopes
  scope_count: 24
  slug: swamp-club-scopes
  summary_line: 24 scopes
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 15.1
      score: 31.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.88
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.5
    catalog_earned_first_party: 24.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 52.0
    developer_ergonomics: 62.8
    discoverability: 69.6
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Swamp Club Authentication
  slug: swamp-club-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Swamp Club Domain Security
  slug: swamp-club-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swamp-club
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Workflows
- Developer Tools
- CLI
- Extensions
website: https://swamp-club.com
---
