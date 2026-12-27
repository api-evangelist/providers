---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: LOOQME Agentic Access
  operation_count: 5
  slug: looqme-io-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 2
apis:
- description: 'Remote streamable-HTTP MCP server that lets Claude, ChatGPT, Cursor, VS Code and other AI assistants search the GetBuzz media and social media monitoring index in natural language. Protected by OAuth '
  name: GetBuzz MCP Server
  slug: getbuzz-mcp
- description: Customer API returning the articles collected in a LOOQME Hub feed, filtered by period, keyword, tag, source country and level, media type, tone and other attributes. Credentials are issued by a LOOQM
  name: LOOQME Feed Articles API
  slug: feed-articles-api
- description: Customer search API over the LOOQME media crawler index using Solr-style query parameters. Basic-auth credentials are issued by a LOOQME account manager.
  name: LOOQME Media API
  slug: media-api
- description: Customer search API over transcribed TV broadcast content, with text queries, date ranges and channel filters. Basic-auth credentials are issued by a LOOQME account manager.
  name: LOOQME TV Articles API
  slug: tv-articles-api
- description: Customer search API over social network posts collected by LOOQME, with text queries, date ranges and source filters. Basic-auth credentials are issued by a LOOQME account manager.
  name: LOOQME SocialNetworks API
  slug: socialnetworks-api
- baseURL: https://getbuzz.looqme.io
  baseurl_source: declared
  description: Exchange your credentials for the token every other call carries.
  name: LOOQME Authentication API
  slug: looqme-io-authentication-api
- baseURL: https://getbuzz.looqme.io
  baseurl_source: declared
  description: Search over everything monitored across media and social networks, for any period.
  name: LOOQME Search API
  slug: looqme-io-search-api
- baseURL: https://getbuzz.looqme.io
  baseurl_source: declared
  description: How much of the plan this account has used, and what is left.
  name: LOOQME Usage API
  slug: looqme-io-usage-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/looqme-io/agentic-access/looqme-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/looqme-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/looqme-io/rate-limits/looqme-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/looqme-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/looqme-io/plans/looqme-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/looqme-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/rules/looqme-io-rules.yml
  title: ''
  type: Spectral
  url: rules/looqme-io-rules.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/json-ld/looqme-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/looqme-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/looqme-io/vocabulary/looqme-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/looqme-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/looqme-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/data-model/looqme-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/looqme-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/conventions/looqme-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/looqme-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/looqme-io/scopes/looqme-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/looqme-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/lifecycle/looqme-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/looqme-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/errors/looqme-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/looqme-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/looqme-io/conformance/looqme-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/looqme-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/looqme-io/overlays/looqme-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/looqme-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/looqme-io/mcp/looqme-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/looqme-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/looqme-io/mcp/looqme-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/looqme-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/looqme-io/well-known/looqme-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/looqme-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/looqme-io/hosts/looqme-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/looqme-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/looqme-io/integrations/looqme-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/looqme-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/looqme-io/vendors/looqme-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/looqme-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/looqme-io/authentication/looqme-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/looqme-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/looqme-io/security/looqme-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looqme-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://looqme.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getbuzz.looqme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.looqme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://getbuzz.looqme.io/api/public-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://getbuzz.looqme.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://api.looqme.io/signup
- group: start
  title: ''
  type: Login
  url: https://getbuzz.looqme.io/dashboard
- group: operate
  title: ''
  type: Support
  url: https://help.looqme.io/en
- group: company
  title: ''
  type: Blog
  url: https://www.looqme.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbuzz.looqme.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbuzz.looqme.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getbuzz.looqme.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/looqme
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/looqme/
created: '2026-12-25'
description: LOOQME is a Kyiv-based media and social media monitoring company (operated by LOOK MEDIA LLC, EDRPOU 41462872) behind LOOQME Hub, a brand-mention monitoring and analytics service covering online media, print, TV, radio, social networks, forums and reviews with deep coverage of Ukrainian and Central and Eastern European markets. Its GetBuzz product exposes that monitoring index to developers and AI assistants through a token-authenticated REST API (media and social-network search plus plan usage) and a remote OAuth-protected MCP server listed in the official MCP registry as io.looqme.getbuzz/mcp. Older LOOQME Feed Articles, Media, TV and SocialNetworks APIs are documented for existing customers at docs.looqme.io.
image: https://cdn.prod.website-files.com/66bcca8687ad6ab075139f9d/674234efb95441ebd2c40a4f_cover.png
json_schemas:
- name: Login
  property_count: 2
  slug: looqme-io-login
- name: SearchMediaRequest
  property_count: 12
  slug: looqme-io-search-media-request
- name: SearchMediaResults
  property_count: 3
  slug: looqme-io-search-media-results
- name: SearchSocialRequest
  property_count: 12
  slug: looqme-io-search-social-request
- name: SearchSocialResults
  property_count: 3
  slug: looqme-io-search-social-results
- name: UsageResponse
  property_count: 6
  slug: looqme-io-usage-response
jsonld:
- class_count: 21
  name: Looqme Io Context
  property_count: 107
  slug: looqme-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at getbuzz.looqme.io over streamable HTTP requiring OAuth; 3 tools listed.
  name: LOOQME MCP Server
  slug: io-looqme-getbuzz-mcp
modified: '2026-12-25'
name: LOOQME
nav: Providers
network: true
overview: 'LOOQME publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Search API, Usage API, and 5 more. Tagged areas include Company, Media Monitoring, Social Listening, Brand Monitoring, and Search.


  The LOOQME catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LOOQME''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, engineering blog, and 29 more developer resources.'
plans:
- name: LOOQME Plans Pricing
  plan_count: 4
  slug: looqme-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: LOOQME Rate Limits
  slug: looqme-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LOOQME API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: looqme-io-rules
scopes:
- name: LOOQME Scopes
  scope_count: 2
  slug: looqme-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.91
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 45.9
    discoverability: 68.3
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LOOQME Authentication
  slug: looqme-io-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: LOOQME Domain Security
  slug: looqme-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: check-plan-usage
  slug: looqme-io-check-plan-usage
  url: https://artifacts.apis.io/looqme-io/skills/looqme-io-check-plan-usage.md
- name: search-brand-mentions
  slug: looqme-io-search-brand-mentions
  url: https://artifacts.apis.io/looqme-io/skills/looqme-io-search-brand-mentions.md
slug: looqme-io
tags:
- Company
- Media Monitoring
- Social Listening
- Brand Monitoring
- Search
- MCP
- Ukraine
website: https://looqme.io/
---
