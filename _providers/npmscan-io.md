---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, read-only remote MCP server (Streamable HTTP) with tools to check one package, check a lockfile or manifest, scan a public GitHub repository, and read one advisory, answered from OSV.dev data wi
  name: NPMscan MCP Server
  slug: npmscan-mcp-server
artifact_total: 8
common:
- group: design
  title: ''
  type: Webhooks
  url: https://npmscan.io/package/composer/symfony/webhook
- group: build
  title: ''
  type: SDKs
  url: https://npmscan.io/package/composer/mcp/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://npmscan.io/package/composer/georgringer/news
- group: operate
  href: https://artifacts.apis.io/npmscan-io/rate-limits/npmscan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/npmscan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/npmscan-io/plans/npmscan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/npmscan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/npmscan-io/conventions/npmscan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/npmscan-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/npmscan-io/security/npmscan-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/npmscan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/npmscan-io/authentication/npmscan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/npmscan-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/npmscan-io/conformance/npmscan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/npmscan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/npmscan-io/well-known/npmscan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/npmscan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/npmscan-io/hosts/npmscan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/npmscan-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/npmscan-io/integrations/npmscan-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/npmscan-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/npmscan-io/vendors/npmscan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/npmscan-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/npmscan-io/security/npmscan-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/npmscan-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/npmscan-io/security/npmscan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/npmscan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/npmscan-io/security/npmscan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/npmscan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://npmscan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://npmscan.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://npmscan.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://npmscan.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://npmscan.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://npmscan.io/privacy
- group: company
  title: ''
  type: About
  url: https://npmscan.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://npmscan.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://npmscan.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://npmscan.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://npmscan.io/security
created: '2026-12-25'
description: NPMscan is a dependency-security service built and run by a London-based developer. It watches the GitHub projects you pick, reads their committed lockfiles and checks npm, Composer, PyPI, RubyGems, Go, Maven and NuGet dependencies against OSV.dev advisories, rescanning weekly and emailing what changed. It publishes public package and advisory pages with markdown twins for agents, and a free, anonymous, read-only remote MCP server (io.npmscan/scanner) that lets AI coding agents check a package, a lockfile or a public repository before installing anything.
image: https://npmscan.io/icon-512.png
layout: provider
mcp_servers:
- description: Free, read-only remote MCP server that checks npm, PyPI, Composer, RubyGems, Go, Maven and NuGet packages and lockfiles against OSV.dev advisories and returns the version that fixes each one. No accou
  name: NPMscan MCP server
  slug: npmscan
modified: '2026-12-25'
name: NPMscan
nav: Providers
network: true
overview: 'NPMscan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Software Supply Chain, Dependency Scanning, and Vulnerabilities.


  NPMscan''s developer surface includes authentication, documentation, pricing, signup flow, and 23 more developer resources.'
plans:
- name: NPMscan Plans Pricing
  plan_count: 2
  slug: npmscan-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: NPMscan Rate Limits
  slug: npmscan-io-rate-limits
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.29
      facet: regulatory
      mean: 15.1
      score: 50.4
      weight: 0.15
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 80.0
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NPMscan Authentication
  slug: npmscan-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NPMscan Domain Security
  slug: npmscan-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NPMscan Vulnerability Disclosure
  slug: npmscan-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: NPMscan Trust Center
  slug: npmscan-io-trust-center
  summary_line: trust center published
slug: npmscan-io
tags:
- Company
- Security
- Software Supply Chain
- Dependency Scanning
- Vulnerabilities
- Open Source
- MCP
- Developer Tools
website: https://npmscan.io/
---
