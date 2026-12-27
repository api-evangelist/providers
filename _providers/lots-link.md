---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: LotsLink Agentic Access
  operation_count: 44
  slug: lots-link-agentic-access
  summary_line: 44 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lots.link
  baseurl_source: declared
  description: REST API for LotsLink short links, QR codes, campaign projects, branded custom domains, workspaces and click analytics, published by LotsTech as an OpenAPI 3.1 contract. Authenticate with an API key (
  name: LotsLink API
  slug: lots-link-lotslink-api
- description: Remote Model Context Protocol server (Streamable HTTP) exposing every LotsLink capability as a tool for AI agents, secured with OAuth 2.1 with PKCE and dynamic client registration, listed in the offic
  name: LotsLink MCP Server
  slug: lotslink-mcp
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/lots-link/rate-limits/lots-link-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lots-link-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lots-link/json-ld/lots-link-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-link-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-link/data-model/lots-link-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-link-data-model.yml
- group: build
  href: https://artifacts.apis.io/lots-link/cli/lots-link-cli.yml
  title: ''
  type: CLI
  url: cli/lots-link-cli.yml
- group: design
  href: https://artifacts.apis.io/lots-link/conventions/lots-link-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lots-link-conventions.yml
- group: design
  href: https://artifacts.apis.io/lots-link/errors/lots-link-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-link-error-codes.yml
- group: build
  href: https://artifacts.apis.io/lots-link/integrations/lots-link-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lots-link-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lots-link/packages/lots-link-packages.yml
  title: ''
  type: SDKs
  url: packages/lots-link-packages.yml
- group: build
  href: https://artifacts.apis.io/lots-link/packages/lots-link-packages.yml
  title: ''
  type: Packages
  url: packages/lots-link-packages.yml
- group: auth
  href: https://artifacts.apis.io/lots-link/scopes/lots-link-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lots-link-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lots-link/well-known/lots-link-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-link-www-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-link/agentic-access/lots-link-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-link-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lots-link/plans/lots-link-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-link-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-link/rules/lots-link-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-link-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-link/vocabulary/lots-link-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-link-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lots-link/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lots-link/changelog/lots-link-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-link-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-link/errors/lots-link-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-link-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lots-link/conformance/lots-link-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-link-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-link/llms/lots-link-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-link-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-link/well-known/lots-link-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-link-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-link/well-known/lots-link-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-link-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-link/well-known/lots-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-link-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-link/hosts/lots-link-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-link-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-link/vendors/lots-link-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-link-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.lots.link/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.link/changelog
- group: auth
  href: https://artifacts.apis.io/lots-link/authentication/lots-link-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-link-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lots-link/security/lots-link-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-link-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-link/security/lots-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-link-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.link/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.link/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.link/pricing
- group: company
  title: ''
  type: Blog
  url: https://lots.link/blog
- group: operate
  title: ''
  type: Support
  url: https://lots.link/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lots.link/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lots.link/terms-of-service
- group: operate
  title: ''
  type: Roadmap
  url: https://support.lots.link/roadmap
- group: docs
  title: ''
  type: APIReference
  url: https://api.lots.link/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://lots.link/setup.md
created: '2026-11-17'
description: LotsLink provides a free, unlimited URL shortener and QR code generator with analytics, custom domains, and AI agents. It offers tiered pricing, workspace collaboration, and integrates with LotsTech products like LotsSocial and LotsBlog. Users can create short links instantly, track clicks by source, campaign, device, and location, and export data via a REST API or MCP server. The platform emphasizes security, data encryption, and easy domain management, catering to individuals, agencies, and businesses.
image: https://lots.link/opengraph-image
jsonld:
- class_count: 1
  name: Lots Link Context
  property_count: 2
  slug: lots-link-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.link requiring OAuth; 43 tools listed.
  name: LotsLink MCP server
  slug: lotslink-mcp-server
modified: '2026-12-18'
name: LotsLink
nav: Providers
network: true
overview: 'LotsLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, URL Shorteners, QR Codes, Analytics, and AI Agents.


  The LotsLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsLink''s developer surface includes CLI, changelog, authentication, documentation, pricing, engineering blog, support, and 34 more developer resources.'
plans:
- name: LotsLink Plans Pricing
  plan_count: 4
  slug: lots-link-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: LotsLink Rate Limits
  slug: lots-link-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: LotsLink API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: lots-link-rules
scopes:
- name: LotsLink Scopes
  scope_count: 6
  slug: lots-link-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.34
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lots-link/lots-link-2026-12-08T225345.png
security:
- kind: authentication
  name: LotsLink Authentication
  slug: lots-link-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsLink Domain Security
  slug: lots-link-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsLink Vulnerability Disclosure
  slug: lots-link-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: lots-link-manage-workspace-members
  slug: lots-link-manage-workspace-members
  url: https://artifacts.apis.io/lots-link/skills/lots-link-manage-workspace-members.md
- name: lots-link
  slug: lots-link-skill
  url: https://artifacts.apis.io/lots-link/skills/lots-link-skill.md
slug: lots-link
tags:
- Company
- URL Shorteners
- QR Codes
- Analytics
- AI Agents
website: https://lots.link/
---
