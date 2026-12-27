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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Nulink Affiliate Network Agentic Access
  operation_count: 21
  slug: nu-link-io-agentic-access
  summary_line: 21 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Two-sided remote Model Context Protocol server (nulink-mcp, Streamable HTTP) for publisher and brand agents, with OAuth 2.1 PKCE and Dynamic Client Registration; a live tools/list returned 17 tools (p
  name: Nulink MCP Server
  slug: nulink-mcp-server
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Advertisers API from Nulink Affiliate Network, for advertisers.
  name: Nulink Affiliate Network Advertisers API
  slug: nu-link-io-advertisers-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Brands API from Nulink Affiliate Network, for brands.
  name: Nulink Affiliate Network Brands API
  slug: nu-link-io-brands-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Catalog API from Nulink Affiliate Network, for catalog.
  name: Nulink Affiliate Network Catalog API
  slug: nu-link-io-catalog-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Channels API from Nulink Affiliate Network, for channels.
  name: Nulink Affiliate Network Channels API
  slug: nu-link-io-channels-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Direct Brands API from Nulink Affiliate Network, for direct brands.
  name: Nulink Affiliate Network Direct Brands API
  slug: nu-link-io-direct-brands-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Links API from Nulink Affiliate Network, for links.
  name: Nulink Affiliate Network Links API
  slug: nu-link-io-links-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Oauth API from Nulink Affiliate Network, for oauth.
  name: Nulink Affiliate Network OAuth API
  slug: nu-link-io-oauth-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Registrations API from Nulink Affiliate Network, for registrations.
  name: Nulink Affiliate Network Registrations API
  slug: nu-link-io-registrations-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The Transactions API from Nulink Affiliate Network, for transactions.
  name: Nulink Affiliate Network Transactions API
  slug: nu-link-io-transactions-api
- baseURL: https://api.nu-link.io
  baseurl_source: declared
  description: The .well Known API from Nulink Affiliate Network, for .well known.
  name: Nulink Affiliate Network .well Known API
  slug: nu-link-io-well-known-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/nu-link-io/agentic-access/nu-link-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nu-link-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nu-link-io/rate-limits/nu-link-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nu-link-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nu-link-io/plans/nu-link-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nu-link-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/rules/nu-link-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nu-link-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/json-ld/nu-link-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nu-link-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nu-link-io/vocabulary/nu-link-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nu-link-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nu-link-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/data-model/nu-link-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nu-link-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/components/nu-link-io-components.yml
  title: ''
  type: Components
  url: components/nu-link-io-components.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/conventions/nu-link-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nu-link-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nu-link-io/scopes/nu-link-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nu-link-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/lifecycle/nu-link-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nu-link-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/errors/nu-link-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nu-link-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nu-link-io/conformance/nu-link-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nu-link-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nu-link-io/overlays/nu-link-io-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nu-link-io-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nu-link-io/llms/nu-link-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nu-link-io-llms.txt
- group: other
  href: https://artifacts.apis.io/nu-link-io/a2a/nu-link-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nu-link-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/nu-link-io/mcp/nu-link-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nu-link-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nu-link-io/mcp/nu-link-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nu-link-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nu-link-io/well-known/nu-link-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nu-link-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nu-link-io/hosts/nu-link-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nu-link-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nu-link-io/integrations/nu-link-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nu-link-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nu-link-io/vendors/nu-link-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nu-link-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nu-link-io/authentication/nu-link-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nu-link-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nu-link.io/
- group: auth
  href: https://artifacts.apis.io/nu-link-io/security/nu-link-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nu-link-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nu-link.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://nu-link.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.nu-link.io/docs
- group: company
  title: ''
  type: Blog
  url: https://nu-link.io/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://nu-link.io/faq/
- group: operate
  title: ''
  type: Support
  url: mailto:support@nu-link.io
- group: start
  title: ''
  type: SignUp
  url: https://platform.nu-link.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nu-link.io/terms-conditions-privacy-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nu-link.io/terms-conditions-privacy-policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nu-link.io/llms.txt
created: '2026-12-25'
description: Nulink (nu-link.io), also called the Nulink Affiliate Network, is a Fort Lauderdale, Florida based affiliate marketing network that connects publishers, content creators, AI shopping agents and brands. It offers a publisher platform for tracked affiliate links, click attribution and commission reporting, a Direct Brands Network for running affiliate and creator programs with first-party and server-to-server tracking, a REST API secured with OAuth 2.1 and bearer tokens, and a two-sided remote Model Context Protocol (MCP) server for publisher and brand agents. It is not affiliated with the Web3 project NuLink.
examples:
- key_count: 3
  name: Nulink Affiliate Network Mcp Tools List
  slug: nu-link-io-mcp-tools-list
image: https://nu-link.io/images/logo-dark.png
json_schemas:
- name: AgentRegistrationRequest
  property_count: 9
  slug: nu-link-io-agent-registration-request
- name: BrandConversionPublic
  property_count: 7
  slug: nu-link-io-brand-conversion-public
- name: BrandOverviewResponse
  property_count: 7
  slug: nu-link-io-brand-overview-response
- name: BrandPartnershipPublic
  property_count: 6
  slug: nu-link-io-brand-partnership-public
- name: CreateLinkRequest
  property_count: 7
  slug: nu-link-io-create-link-request
- name: OAuthRegisterResponse
  property_count: 5
  slug: nu-link-io-oauth-register-response
jsonld:
- class_count: 32
  name: Nu Link Io Context
  property_count: 97
  slug: nu-link-io-context
layout: provider
mcp_servers:
- description: Official two-sided Rust MCP server (nulink-mcp) for publisher and brand agents. Nulink documents it as a remote Streamable HTTP endpoint and as a local stdio binary.
  name: Nulink MCP Server (nulink-mcp)
  slug: nulink-mcp-server-nulink-mcp
modified: '2026-12-25'
name: Nulink Affiliate Network
nav: Providers
network: true
overview: 'Nulink Affiliate Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Advertisers API, Brands API, Catalog API, and 8 more. Tagged areas include Company, Affiliate Marketing, Advertising, Publishers, and Link Tracking.


  The Nulink Affiliate Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nulink Affiliate Network''s developer surface includes authentication, documentation, API reference, engineering blog, support, signup flow, and 30 more developer resources.'
plans:
- name: Nulink Affiliate Network Plans Pricing
  plan_count: 1
  slug: nu-link-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Nulink Affiliate Network Rate Limits
  slug: nu-link-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Nulink Affiliate Network API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 7
  slug: nu-link-io-rules
scopes:
- name: Nulink Affiliate Network Scopes
  scope_count: 7
  slug: nu-link-io-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.63
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 64.8
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 19.0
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
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nulink Affiliate Network Authentication
  slug: nu-link-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nulink Affiliate Network Domain Security
  slug: nu-link-io-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: find-and-monetize-a-brand
  slug: nu-link-io-find-and-monetize-a-brand
  url: https://artifacts.apis.io/nu-link-io/skills/nu-link-io-find-and-monetize-a-brand.md
- name: join-a-direct-brand-program
  slug: nu-link-io-join-a-direct-brand-program
  url: https://artifacts.apis.io/nu-link-io/skills/nu-link-io-join-a-direct-brand-program.md
- name: manage-brand-partnerships
  slug: nu-link-io-manage-brand-partnerships
  url: https://artifacts.apis.io/nu-link-io/skills/nu-link-io-manage-brand-partnerships.md
- name: monthly-earnings-report
  slug: nu-link-io-monthly-earnings-report
  url: https://artifacts.apis.io/nu-link-io/skills/nu-link-io-monthly-earnings-report.md
- name: onboard-a-new-publisher
  slug: nu-link-io-onboard-a-new-publisher
  url: https://artifacts.apis.io/nu-link-io/skills/nu-link-io-onboard-a-new-publisher.md
slug: nu-link-io
tags:
- Company
- Affiliate Marketing
- Advertising
- Publishers
- Link Tracking
- Commissions
- MCP
- AI Agents
- E-Commerce
website: https://nu-link.io/
---
