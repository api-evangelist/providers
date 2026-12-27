---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Untax Agentic Access
  operation_count: 14
  slug: untax-io-agentic-access
  summary_line: 14 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Audits API from Untax, for audits.
  name: Untax Audits API
  slug: untax-io-audits-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Escrow API from Untax, for escrow.
  name: Untax Escrow API
  slug: untax-io-escrow-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Evidence API from Untax, for evidence.
  name: Untax Evidence API
  slug: untax-io-evidence-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Mcp API from Untax, for mcp.
  name: Untax MCP API
  slug: untax-io-mcp-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Microtransactions API from Untax, for microtransactions.
  name: Untax Microtransactions API
  slug: untax-io-microtransactions-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Oauth API from Untax, for oauth.
  name: Untax OAuth API
  slug: untax-io-oauth-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Pay API from Untax, for pay.
  name: Untax Pay API
  slug: untax-io-pay-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Properties API from Untax, for properties.
  name: Untax Properties API
  slug: untax-io-properties-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Veteran API from Untax, for veteran.
  name: Untax Veteran API
  slug: untax-io-veteran-api
- baseURL: https://untax.io
  baseurl_source: declared
  description: The Webhooks API from Untax, for webhooks.
  name: Untax Webhooks API
  slug: untax-io-webhooks-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/untax-io/agentic-access/untax-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/untax-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/untax-io/plans/untax-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/untax-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/untax-io/rules/untax-io-rules.yml
  title: ''
  type: Spectral
  url: rules/untax-io-rules.yml
- group: design
  href: https://artifacts.apis.io/untax-io/conventions/untax-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/untax-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/untax-io/conventions/untax-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/untax-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://untax.io/privacy
- group: design
  href: https://artifacts.apis.io/untax-io/errors/untax-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/untax-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/untax-io/conformance/untax-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/untax-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/untax-io/llms/untax-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/untax-io-llms.txt
- group: other
  href: https://artifacts.apis.io/untax-io/a2a/untax-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/untax-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/untax-io/mcp/untax-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/untax-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/untax-io/well-known/untax-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/untax-io-security.txt
- group: agent
  href: https://artifacts.apis.io/untax-io/well-known/untax-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/untax-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/untax-io/hosts/untax-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/untax-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/untax-io/vendors/untax-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/untax-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://untax.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mooshee
- group: docs
  title: ''
  type: Documentation
  url: https://untax.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://untax.io/integrations/0.4.1
- group: docs
  title: ''
  type: APIReference
  url: https://untax.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/untax-io/scopes/untax-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/untax-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/untax-io/authentication/untax-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/untax-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/untax-io/security/untax-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/untax-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/untax-io/security/untax-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/untax-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://untax.io/
- group: company
  title: ''
  type: About
  url: https://untax.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://untax.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://untax.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://untax.io/pricing
created: '2026-12-24'
description: Untax is a veteran‑owned company that helps homeowners review property tax assessments and seek potential savings. Founded by Army veteran Daniel Hallman, Untax offers free veteran support, planned fee‑based services, and tools to compare property records, though payments and filing are currently disabled in its pilot phase. The service provides property tax guides, appeal assistance, and integrates with GISDB for county data.
image: https://untax.io/assets/og-untax.png
layout: provider
mcp_servers:
- description: Remote MCP server at untax.io.
  name: Untax MCP Server
  slug: untax-io-mcp-yml
modified: '2026-12-24'
name: Untax
nav: Providers
network: true
overview: 'Untax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audits API, Escrow API, Evidence API, and 7 more. Tagged areas include Company, Property Tax, Veteran Owned, Real Estate, and Financial Tech.


  The Untax catalog on APIs.io includes 1 Spectral governance ruleset.


  Untax''s developer surface includes support, documentation, getting-started guide, API reference, authentication, pricing, and 23 more developer resources.'
plans:
- name: Untax Plans Pricing
  plan_count: 11
  slug: untax-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Untax API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: untax-io-rules
scopes:
- name: Untax Scopes
  scope_count: 3
  slug: untax-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 44.2
    discoverability: 85.0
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
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Untax Authentication
  slug: untax-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Untax Domain Security
  slug: untax-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Untax Vulnerability Disclosure
  slug: untax-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: untax-io
tags:
- Company
- Property Tax
- Veteran Owned
- Real Estate
- Financial Tech
website: https://untax.io/
---
