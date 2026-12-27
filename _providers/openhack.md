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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP, OAuth sign-in through app.openhack.com) that lets coding agents list organizations and projects, read scans and findings with their evidence, and inspect pen
  name: OpenHack MCP
  slug: openhack-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/openhack/plans/openhack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openhack-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/openhack/cli/openhack-cli.yml
  title: ''
  type: CLI
  url: cli/openhack-cli.yml
- group: operate
  href: https://artifacts.apis.io/openhack/changelog/openhack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openhack-changelog.yml
- group: design
  href: https://artifacts.apis.io/openhack/conventions/openhack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openhack-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://openhack.com/trust
- group: auth
  title: ''
  type: Security
  url: https://openhack.com/security/disclosure
- group: auth
  href: https://artifacts.apis.io/openhack/authentication/openhack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openhack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openhack/scopes/openhack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openhack-scopes.yml
- group: design
  href: https://artifacts.apis.io/openhack/conformance/openhack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openhack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openhack/llms/openhack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openhack-llms.txt
- group: agent
  href: https://artifacts.apis.io/openhack/mcp/openhack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openhack-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openhack/well-known/openhack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openhack-security.txt
- group: agent
  href: https://artifacts.apis.io/openhack/well-known/openhack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openhack-well-known.yml
- group: other
  href: https://artifacts.apis.io/openhack/hosts/openhack-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openhack-hosts.yml
- group: build
  href: https://artifacts.apis.io/openhack/integrations/openhack-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openhack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openhack/vendors/openhack-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openhack-vendors.yml
- group: build
  href: https://artifacts.apis.io/openhack/packages/openhack-packages.yml
  title: ''
  type: SDKs
  url: packages/openhack-packages.yml
- group: build
  href: https://artifacts.apis.io/openhack/packages/openhack-packages.yml
  title: ''
  type: Packages
  url: packages/openhack-packages.yml
- group: auth
  href: https://artifacts.apis.io/openhack/security/openhack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openhack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openhack/security/openhack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openhack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openhack/security/openhack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openhack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openhack.com
- group: docs
  title: ''
  type: Documentation
  url: https://openhack.com/docs/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://openhack.com/docs/platform/scans
- group: company
  title: ''
  type: Blog
  url: https://openhack.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openhackai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/openhackai/OpenHack
- group: commercial
  title: ''
  type: Pricing
  url: https://openhack.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.openhack.com
- group: operate
  title: ''
  type: Support
  url: https://openhack.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openhack.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openhack.com/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.openhack.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://openhack.com/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://openhack.com/legal/privacy
created: '2026-12-23'
description: OpenHack, Inc. builds an always-on AI security engineer that finds, verifies, prioritizes and helps fix vulnerabilities across codebases and live applications. Its open-source CLI and local dashboard (AGPL-3.0) run scans and pentests on your own machine with a choice of model providers, and the managed platform at app.openhack.com adds continuous repository scanning, pull request security reviews, supply chain analysis, SBOM export, team controls and fix pull requests. Coding agents reach platform projects, scans, findings and pentest reports through a hosted, OAuth-protected remote MCP server. Backed by Y Combinator; not affiliated with Microsoft OpenHack events.
image: https://openhack.com/opengraph-image?896ef9a9a244296e
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openhack.com over streamable HTTP requiring OAuth; 30 tools listed.
  name: OpenHack MCP
  slug: openhack-mcp
modified: '2026-12-23'
name: OpenHack
nav: Providers
network: true
overview: 'OpenHack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Vulnerability Management, and Penetration Testing.


  OpenHack''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: OpenHack Plans Pricing
  plan_count: 2
  slug: openhack-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: OpenHack Rate Limits
  slug: openhack-rate-limits
scopes:
- name: OpenHack Scopes
  scope_count: 2
  slug: openhack-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.28
      facet: regulatory
      mean: 15.1
      score: 57.0
      weight: 0.15
    base: 38.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenHack Authentication
  slug: openhack-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenHack Domain Security
  slug: openhack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenHack Vulnerability Disclosure
  slug: openhack-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OpenHack Trust Center
  slug: openhack-trust-center
  summary_line: SOC 2 Type I, HIPAA, GDPR
slug: openhack
tags:
- Company
- Security
- Application Security
- Vulnerability Management
- Penetration Testing
- AI Agents
- MCP
- Supply Chain Security
website: https://openhack.com
---
