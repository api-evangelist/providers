---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio MCP server (tools brandon_gates, brandon_audit, brandon_init_rules) and CLI (install, auth, gates, audit, init, serve) distributed on npm as getbrandon. It runs on the developer machine ag
  name: Brandon MCP Server and CLI
  slug: brandon-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/getbrandon-io/cli/getbrandon-io-cli.yml
  title: ''
  type: CLI
  url: cli/getbrandon-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/getbrandon-io/changelog/getbrandon-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getbrandon-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/gbo-studio/brandon-mcp/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/getbrandon-io/lifecycle/getbrandon-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getbrandon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getbrandon-io/conformance/getbrandon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getbrandon-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getbrandon-io/llms/getbrandon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbrandon-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/getbrandon-io/mcp/getbrandon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getbrandon-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getbrandon-io/well-known/getbrandon-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getbrandon-io-security.txt
- group: agent
  href: https://artifacts.apis.io/getbrandon-io/well-known/getbrandon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbrandon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbrandon-io/hosts/getbrandon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getbrandon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getbrandon-io/integrations/getbrandon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getbrandon-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getbrandon-io/vendors/getbrandon-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getbrandon-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getbrandon-io/packages/getbrandon-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getbrandon-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getbrandon-io/packages/getbrandon-io-packages.yml
  title: ''
  type: Packages
  url: packages/getbrandon-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/getbrandon-io/security/getbrandon-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbrandon-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbrandon-io/security/getbrandon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbrandon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbrandon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getbrandon.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://getbrandon.io/claude-code-mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gbo-studio
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/gbo-studio/brandon-mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbrandon.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbrandon.io/legal
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/gbo-studio/brandon-mcp/blob/main/CHANGELOG.md
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/gbo-studio/brandon-mcp/blob/main/ROADMAP.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/gbo-studio/brandon-mcp/issues
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getbrandon.io/privacy
created: '2026-12-25'
description: 'Brandon (getbrandon) is an open-source, Apache-2.0 visual design gate for coding agents and CI, built by gbo-studio (operator: Sascha Ertel, sole proprietorship, Greven, Germany). It ships as the getbrandon npm package: a CLI and a local stdio MCP server that render live or local URLs in headless Chrome at desktop and mobile widths, run deterministic launch gates (overflow, contrast, alt text, broken images, fonts, console errors, consent and more) with no API key, enforce brandon.md and DESIGN.md brand contracts, and optionally run a bring-your-own-key vision critic. No hosted HTTP API is published.'
image: https://getbrandon.io/og-image.jpg
layout: provider
mcp_servers:
- description: Open-source (Apache-2.0) stdio MCP server and CLI visual design gate for coding agents and CI, distributed on npm as getbrandon and listed in the Official MCP Registry as io.github.gbo-studio/brandon.
  name: Brandon MCP server (getbrandon)
  slug: brandon-mcp-server-getbrandon
modified: '2026-12-25'
name: Brandon
nav: Providers
network: true
overview: 'Brandon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Developer Tools, Design, and CLI.


  Brandon''s developer surface includes CLI, changelog, documentation, getting-started guide, support, and 22 more developer resources.'
plans:
- name: Brandon Plans Pricing
  plan_count: 0
  slug: getbrandon-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Brandon Rate Limits
  slug: getbrandon-io-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.72
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.3
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brandon Domain Security
  slug: getbrandon-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Brandon Vulnerability Disclosure
  slug: getbrandon-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getbrandon-io
tags:
- Company
- MCP
- Developer Tools
- Design
- CLI
- Visual Testing
- Accessibility
- Continuous Integration
- Open Source
website: https://getbrandon.io/
---
