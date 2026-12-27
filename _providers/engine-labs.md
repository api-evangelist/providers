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
  - rate-limits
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Inbound webhook for a co.new workspace (paid plans). Another service sends a POST request with a JSON body (for example {"event":"team.message","payload":{"message":"..."}}) to the per-workspace webho
  name: co.new Automation Webhooks
  slug: co-new-automation-webhooks
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/engine-labs/rate-limits/engine-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/engine-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/engine-labs/plans/engine-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engine-labs-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/engine-labs/cli/engine-labs-cli.yml
  title: ''
  type: CLI
  url: cli/engine-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/engine-labs/changelog/engine-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/engine-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/engine-labs/conventions/engine-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/engine-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/engine-labs/conventions/engine-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/engine-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/engine-labs/security/engine-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/engine-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/engine-labs/authentication/engine-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/engine-labs-authentication.yml
- group: operate
  href: https://artifacts.apis.io/engine-labs/lifecycle/engine-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/engine-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/engine-labs/lifecycle/engine-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/engine-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/engine-labs/llms/engine-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engine-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/engine-labs/a2a/engine-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/engine-labs-a2a.yml
- group: auth
  href: https://artifacts.apis.io/engine-labs/well-known/engine-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/engine-labs-security.txt
- group: agent
  href: https://artifacts.apis.io/engine-labs/well-known/engine-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engine-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/engine-labs/hosts/engine-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engine-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/engine-labs/integrations/engine-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/engine-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/engine-labs/vendors/engine-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engine-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/engine-labs/packages/engine-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/engine-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/engine-labs/packages/engine-labs-packages.yml
  title: ''
  type: Packages
  url: packages/engine-labs-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.co.new/changelog
- group: auth
  href: https://artifacts.apis.io/engine-labs/security/engine-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/engine-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/engine-labs/security/engine-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engine-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://co.new/
- group: company
  title: ''
  type: About
  url: https://co.new/about
- group: docs
  title: ''
  type: Documentation
  url: https://docs.co.new/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.co.new/essentials/overview
- group: operate
  title: ''
  type: Support
  url: https://docs.co.new/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.co.new/
- group: commercial
  title: ''
  type: Pricing
  url: https://co.new/pricing
- group: docs
  title: ''
  type: Guides
  url: https://co.new/guides
- group: build
  title: ''
  type: Integrations
  url: https://co.new/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Engine-Labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/55632616
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://co.new/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/codotnew
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codotnew
- group: other
  title: ''
  type: X
  url: https://x.com/codotnew
created: '2026-12-15'
description: Engine Labs is the company behind co.new (formerly cto.new), an AI business builder. Founders chat with an AI team -- an AI lead plus specialist agents -- to build and publish a website or app, connect Stripe payments, manage email and inbox, run ads and marketing campaigns, and handle day-to-day operations from one workspace spanning software engineering, payments, marketing, strategy, growth, communications and operations. The platform integrates with third-party apps and MCP servers. Engine Labs is backed by Kindred Ventures.
image: https://co.new/og.png
layout: provider
mcp_servers:
- description: ''
  name: co.new Docs MCP (Mintlify documentation search)
  slug: co-new-docs-mcp-mintlify-documentation-search
modified: '2026-12-15'
name: Engine Labs
nav: Providers
network: true
overview: 'Engine Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Business Builder, and App Builder.


  Engine Labs'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: Engine Labs Plans Pricing
  plan_count: 4
  slug: engine-labs-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Engine Labs Rate Limits
  slug: engine-labs-rate-limits
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 19.5
      score: 23.0
      weight: 0.15
    base: 37.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.09
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Engine Labs Authentication
  slug: engine-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Engine Labs Domain Security
  slug: engine-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Engine Labs Vulnerability Disclosure
  slug: engine-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: engine-labs
tags:
- Company
- Artificial Intelligence
- AI Agents
- Business Builder
- App Builder
- Website Builder
- Payments
- Marketing Automation
website: https://co.new/
---
