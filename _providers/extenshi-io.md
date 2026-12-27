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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Hosted remote MCP connector (Streamable HTTP, OAuth 2.1 with PKCE) exposing extension catalog research, security scores, market stats, project state, hosted pages, legal and Pay tools and the developm
  name: Extenshi MCP Server
  slug: extenshi-mcp-server
- description: Backend the CLI, local MCP server and Pay SDK call for catalog search, extension details, security findings, market statistics and project state (documented as the CLI --catalog-url and Pay SDK apiUrl
  name: Extenshi Catalog API
  slug: extenshi-catalog-api
- description: Server-side security analysis of packaged browser extensions (.crx, .xpi, .zip) used by extenshi scan and the local MCP scan tool (documented as the CLI --api-url default). Metered in scan credits and
  name: Extenshi Scan API
  slug: extenshi-scan-api
artifact_total: 28
common:
- group: auth
  title: ''
  type: Security
  url: https://blog.extenshi.io/tags/security/
- group: operate
  href: https://artifacts.apis.io/extenshi-io/rate-limits/extenshi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/extenshi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/extenshi-io/plans/extenshi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extenshi-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/extenshi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/extenshi-io/cli/extenshi-io-cli.yml
  title: ''
  type: CLI
  url: cli/extenshi-io-cli.yml
- group: design
  href: https://artifacts.apis.io/extenshi-io/conventions/extenshi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/extenshi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/extenshi-io/conventions/extenshi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/extenshi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/extenshi-io/security/extenshi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/extenshi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/extenshi-io/authentication/extenshi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extenshi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/extenshi-io/scopes/extenshi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/extenshi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/extenshi-io/lifecycle/extenshi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/extenshi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/extenshi-io/conformance/extenshi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extenshi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/extenshi-io/llms/extenshi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extenshi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/extenshi-io/well-known/extenshi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extenshi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/extenshi-io/hosts/extenshi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/extenshi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/extenshi-io/integrations/extenshi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/extenshi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/extenshi-io/vendors/extenshi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/extenshi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/extenshi-io/packages/extenshi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/extenshi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/extenshi-io/packages/extenshi-io-packages.yml
  title: ''
  type: Packages
  url: packages/extenshi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/extenshi-io/security/extenshi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extenshi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extenshi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.extenshi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.extenshi.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.extenshi.io/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.extenshi.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Extenshi-io
- group: commercial
  title: ''
  type: Pricing
  url: https://pricing.extenshi.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catalog.extenshi.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catalog.extenshi.io/terms
- group: operate
  title: ''
  type: Support
  url: https://catalog.extenshi.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.extenshi.io/
- group: start
  title: ''
  type: SignUp
  url: https://auth.extenshi.io/signup
- group: build
  title: ''
  type: CLI
  url: https://docs.extenshi.io/developers/cli
- group: operate
  title: ''
  type: FAQ
  url: https://docs.extenshi.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://catalog.extenshi.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://catalog.extenshi.io/privacy
created: '2026-12-25'
description: 'Extenshi is a platform for browser-extension users and developers: a cross-store catalog of Chrome, Firefox and Edge extensions with automated security analysis and risk scoring, Guard for auditing installed extensions, and developer tools for building, checking and releasing extensions. Its agent surface is a hosted remote MCP connector at mcp.extenshi.io (OAuth 2.1) and the @extenshi/mcp local server, alongside the @extenshi/cli scanner and publisher, the @extenshi/pay paywall SDK and published agent skills. Usage is metered with prepaid credit packs.'
image: https://developers.extenshi.io/og/developers.png
layout: provider
mcp_servers:
- description: Extenshi runs a hosted remote MCP connector (Streamable HTTP, OAuth 2.1 with PKCE) and publishes the @extenshi/mcp npm package for local stdio use with selectable tool profiles (research, security, de
  name: Extenshi MCP Server
  slug: extenshi-mcp-server
modified: '2026-12-25'
name: Extenshi
nav: Providers
network: true
overview: 'Extenshi is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Browser Extension, Security, Developer Tools, MCP, and CLI.


  Extenshi''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: Extenshi Plans Pricing
  plan_count: 14
  slug: extenshi-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Extenshi Rate Limits
  slug: extenshi-io-rate-limits
scopes:
- name: Extenshi Scopes
  scope_count: 8
  slug: extenshi-io-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 45.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 90.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Extenshi Authentication
  slug: extenshi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Extenshi Domain Security
  slug: extenshi-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Extenshi Vulnerability Disclosure
  slug: extenshi-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 18
skills:
- name: extension-analytics
  slug: extenshi-io-extension-analytics
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-analytics.md
- name: extension-browser-changes
  slug: extenshi-io-extension-browser-changes
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-browser-changes.md
- name: extension-build
  slug: extenshi-io-extension-build
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-build.md
- name: extension-compliance
  slug: extenshi-io-extension-compliance
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-compliance.md
- name: extension-icon-design
  slug: extenshi-io-extension-icon-design
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-icon-design.md
- name: extension-localization
  slug: extenshi-io-extension-localization
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-localization.md
- name: extension-market-research
  slug: extenshi-io-extension-market-research
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-market-research.md
- name: extension-onboarding-feedback
  slug: extenshi-io-extension-onboarding-feedback
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-onboarding-feedback.md
- name: extension-paywall
  slug: extenshi-io-extension-paywall
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-paywall.md
- name: extension-planning
  slug: extenshi-io-extension-planning
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-planning.md
- name: extension-release
  slug: extenshi-io-extension-release
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-release.md
- name: extension-scaffold
  slug: extenshi-io-extension-scaffold
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-scaffold.md
- name: extension-security-scan
  slug: extenshi-io-extension-security-scan
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-security-scan.md
- name: extension-store-readiness
  slug: extenshi-io-extension-store-readiness
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-store-readiness.md
- name: extension-surfaces
  slug: extenshi-io-extension-surfaces
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-surfaces.md
- name: extension-testing
  slug: extenshi-io-extension-testing
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-testing.md
- name: extension-vetting
  slug: extenshi-io-extension-vetting
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-extension-vetting.md
- name: installed-extensions-audit
  slug: extenshi-io-installed-extensions-audit
  url: https://artifacts.apis.io/extenshi-io/skills/extenshi-io-installed-extensions-audit.md
slug: extenshi-io
tags:
- Browser Extension
- Security
- Developer Tools
- MCP
- CLI
- Catalog
- Agent Skills
- Chrome Extensions
website: https://extenshi.io/
---
