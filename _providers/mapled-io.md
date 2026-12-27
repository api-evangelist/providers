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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The delivery API under every Mapled SDK - reads of collections, records and singles, the release pointer, form submissions, newsletter subscribe, live data, site users and the publish webhook; any sit
  name: Mapled HTTP API
  slug: mapled-io-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/mapled-io/rate-limits/mapled-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mapled-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mapled-io/plans/mapled-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapled-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/mapled-io/cli/mapled-io-cli.yml
  title: ''
  type: CLI
  url: cli/mapled-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mapled-io/changelog/mapled-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mapled-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mapled-io/conventions/mapled-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mapled-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mapled-io/authentication/mapled-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mapled-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mapled-io/lifecycle/mapled-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mapled-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mapled-io/errors/mapled-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mapled-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mapled-io/conformance/mapled-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapled-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mapled-io/llms/mapled-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapled-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mapled-io/mcp/mapled-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapled-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mapled-io/well-known/mapled-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mapled-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/mapled-io/well-known/mapled-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapled-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapled-io/hosts/mapled-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mapled-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mapled-io/integrations/mapled-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mapled-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mapled-io/vendors/mapled-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mapled-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mapled-io/packages/mapled-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mapled-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mapled-io/packages/mapled-io-packages.yml
  title: ''
  type: Packages
  url: packages/mapled-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mapled-io/security/mapled-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapled-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapled.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mapled.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mapled.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mapled.io/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://mapled.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://mapled.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mapled.io/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mapledhq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mapled.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mapled.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mapled.io/llms.txt
created: '2026-12-25'
description: Mapled is a hosted headless CMS for websites built in code, whether by a developer or by an AI agent. It turns the text, images and products of a coded site (Next.js, Astro, Nuxt, React or plain HTML) into content a team edits in one panel, by hand or through Claude, Codex, Gemini and other MCP clients, with changes going live only on publish. Mapled offers an OAuth-protected remote MCP server, an HTTP API, a CLI and framework SDK packages (@mapled/next, @mapled/astro and others), with Free, Pro and Max plans. Operated by Anton Novoselov, Armenia (per its privacy policy).
image: https://mapled.io/og-mapled.jpg
layout: provider
mcp_servers:
- description: Mapled's MCP server exposes the tools an AI agent uses to model content, set up and wire a coded site to the Mapled headless CMS, edit records, manage forms and workflows, and detach. Tool names below
  name: Mapled MCP Server
  slug: mapled-mcp-server
modified: '2026-12-25'
name: Mapled
nav: Providers
network: true
overview: 'Mapled is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Headless CMS, Content Management, MCP, and AI Agents.


  Mapled''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 23 more developer resources.'
plans:
- name: Mapled Plans Pricing
  plan_count: 3
  slug: mapled-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Mapled Rate Limits
  slug: mapled-io-rate-limits
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 40.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mapled Authentication
  slug: mapled-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Mapled Domain Security
  slug: mapled-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mapled-io
tags:
- Company
- Headless CMS
- Content Management
- MCP
- AI Agents
- Developer Tools
- Websites
website: https://mapled.io/
---
