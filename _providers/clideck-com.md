---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, open-source (Apache-2.0) public Streamable HTTP MCP server that gives AI agents version-aware network knowledge (exact commands, change review, device detection, upgrade guidance, post-change ve
  name: CliDeck MCP - Network Knowledge
  slug: clideck-mcp
- description: OAuth-protected MCP resource on go.clideck.com (the CliDeck platform console). Its protected-resource metadata names the resource "WipeGo MCP", authorization server https://go.clideck.com and scope mc
  name: WipeGo MCP
  slug: wipego-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/clideck-com/rate-limits/clideck-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clideck-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clideck-com/plans/clideck-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clideck-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clideck-com/changelog/clideck-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clideck-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/clideck-com/conventions/clideck-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clideck-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/clideck-com/conventions/clideck-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clideck-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://clideck.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/clideck-com/authentication/clideck-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clideck-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clideck-com/scopes/clideck-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clideck-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/clideck-com/lifecycle/clideck-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clideck-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/clideck-com/llms/clideck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clideck-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/clideck-com/mcp/clideck-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clideck-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clideck-com/well-known/clideck-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clideck-com-security.txt
- group: auth
  href: https://artifacts.apis.io/clideck-com/well-known/clideck-com-safentfs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clideck-com-safentfs-security.txt
- group: auth
  href: https://artifacts.apis.io/clideck-com/well-known/clideck-com-go-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clideck-com-go-security.txt
- group: agent
  href: https://artifacts.apis.io/clideck-com/well-known/clideck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clideck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clideck-com/hosts/clideck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clideck-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clideck-com/integrations/clideck-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clideck-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clideck-com/vendors/clideck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clideck-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/clideck-com/packages/clideck-com-packages.yml
  title: ''
  type: SDKs
  url: packages/clideck-com-packages.yml
- group: build
  href: https://artifacts.apis.io/clideck-com/packages/clideck-com-packages.yml
  title: ''
  type: Packages
  url: packages/clideck-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/clideck-com/security/clideck-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clideck-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clideck-com/security/clideck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clideck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clideck.com/
- group: company
  title: ''
  type: Blog
  url: https://clideck.com/blog
- group: start
  title: ''
  type: Login
  url: https://clideck.com/login
- group: operate
  title: ''
  type: Support
  url: https://clideck.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clideck.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clideck.com/privacy-policy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/SmartRoot7/clideck-mcp
- group: commercial
  href: https://artifacts.apis.io/clideck-com/terms/clideck-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clideck-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clideck-com/privacy/clideck-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clideck-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clideck-com/eligibility/clideck-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clideck-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clideck-com/data-license/clideck-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clideck-com-data-license.yml
created: '2026-11-04'
description: CliDeck (CliDeck LLC, Illinois, USA) is a browser-based terminal workspace and portable console hardware platform for network engineers, data centers, remote hands, ITAD teams, labs and field service. CliDeck Workspace provides SSH, serial console access, runbooks, notes, multi-window layouts and shared terminal sessions; Console Server Go is a pocket-size portable console server and Net Controller a 12-port OOB automation controller for batch provisioning, recovery and documented ITAD workflows. CliDeck also offers asset/workflow/evidence integrations and CliDeck MCP, a free, open-source (Apache-2.0) Streamable HTTP MCP server giving AI agents verified, version-aware network knowledge.
image: https://clideck.com/favicon.svg
layout: provider
mcp_servers:
- description: Free, open-source (Apache-2.0) public Streamable HTTP MCP server from CliDeck giving AI agents version-aware network knowledge. Tool list below is the verbatim result of a live, unauthenticated initia
  name: CliDeck MCP — Network Knowledge
  slug: clideck-mcp-network-knowledge
modified: '2026-11-04'
name: CliDeck
nav: Providers
network: true
overview: 'CliDeck is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Automation, Terminal, SSH, and Serial Console.


  CliDeck''s developer surface includes changelog, authentication, engineering blog, support, and 29 more developer resources.'
plans:
- name: CliDeck Plans Pricing
  plan_count: 1
  slug: clideck-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 10
  name: CliDeck Rate Limits
  slug: clideck-com-rate-limits
scopes:
- name: CliDeck Scopes
  scope_count: 1
  slug: clideck-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 34.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.28
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CliDeck Authentication
  slug: clideck-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CliDeck Domain Security
  slug: clideck-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CliDeck Vulnerability Disclosure
  slug: clideck-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: clideck-com
tags:
- Company
- Network Automation
- Terminal
- SSH
- Serial Console
- Out-of-Band Management
- Console Server
- MCP
- Infrastructure
- ITAD
website: https://clideck.com/
---
