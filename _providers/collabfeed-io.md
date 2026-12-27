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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://collabfeed.io
  baseurl_source: declared
  description: Beta REST API that returns CollabFeed paid-partnership records (creator, brand, niche, post, metrics, estimated post rate, brand contact enrichment) from a single GET endpoint with filters and increme
  name: CollabFeed API
  slug: collabfeed-api
- description: 'Remote streamable-HTTP MCP server that lets Claude, ChatGPT, Cursor and other OAuth-capable MCP clients query CollabFeed partnership data: niches, brands, recent partnerships, rate estimates and per-b'
  name: CollabFeed MCP
  slug: collabfeed-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/collabfeed-io/rate-limits/collabfeed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/collabfeed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/collabfeed-io/plans/collabfeed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collabfeed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/collabfeed-io/rules/collabfeed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/collabfeed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/collabfeed-io/vocabulary/collabfeed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collabfeed-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/collabfeed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/collabfeed-io/conventions/collabfeed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collabfeed-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/collabfeed-io/authentication/collabfeed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/collabfeed-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/collabfeed-io/scopes/collabfeed-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/collabfeed-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/collabfeed-io/lifecycle/collabfeed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collabfeed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collabfeed-io/errors/collabfeed-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/collabfeed-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/collabfeed-io/conformance/collabfeed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collabfeed-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/collabfeed-io/overlays/collabfeed-io-collabfeed-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collabfeed-io-collabfeed-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/collabfeed-io/mcp/collabfeed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/collabfeed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/collabfeed-io/mcp/collabfeed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collabfeed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/collabfeed-io/well-known/collabfeed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collabfeed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/collabfeed-io/hosts/collabfeed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/collabfeed-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/collabfeed-io/integrations/collabfeed-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/collabfeed-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/collabfeed-io/vendors/collabfeed-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/collabfeed-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/collabfeed-io/security/collabfeed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collabfeed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collabfeed.io/
- group: docs
  title: ''
  type: Documentation
  url: https://collabfeed.io/docs/collabfeed-api-beta
- group: commercial
  title: ''
  type: Pricing
  url: https://collabfeed.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://collabfeed.io/blog
- group: operate
  title: ''
  type: Support
  url: https://collabfeed.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collabfeed.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collabfeed.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://collabfeed.io/signup?returnTo=/api-access
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://collabfeed.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://collabfeed.io/mcp
  - status: 200
    url: https://collabfeed.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: CollabFeed tracks paid brand partnerships (sponsored posts) on Instagram, TikTok and YouTube, giving creators a directory of brands that run paid partnerships, rate benchmarks and verified partnership contacts, and giving brands a view of which creators their competitors pay. Developers can pull the partnership records, creator and brand contact enrichment, performance metrics and estimated post rates through a bearer-token REST API (beta), and AI assistants can query the same data through a remote, OAuth-protected MCP server for Claude, ChatGPT and Cursor.
image: https://collabfeed.io/__og-image__/image/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at collabfeed.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: CollabFeed MCP Server
  slug: io-collabfeed-collabfeed
modified: '2026-12-24'
name: CollabFeed
nav: Providers
network: true
overview: 'CollabFeed is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Influencer Marketing, Brand Partnerships, and Social Media.


  The CollabFeed catalog on APIs.io includes 1 Spectral governance ruleset.


  CollabFeed''s developer surface includes authentication, documentation, pricing, engineering blog, support, signup flow, and 22 more developer resources.'
plans:
- name: CollabFeed Plans Pricing
  plan_count: 2
  slug: collabfeed-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: CollabFeed Rate Limits
  slug: collabfeed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: CollabFeed API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: collabfeed-io-rules
scopes:
- name: CollabFeed Scopes
  scope_count: 1
  slug: collabfeed-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 31.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CollabFeed Authentication
  slug: collabfeed-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CollabFeed Domain Security
  slug: collabfeed-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: sync-partnership-records
  slug: collabfeed-io-sync-partnership-records
  url: https://artifacts.apis.io/collabfeed-io/skills/collabfeed-io-sync-partnership-records.md
slug: collabfeed-io
tags:
- Company
- Creator Economy
- Influencer Marketing
- Brand Partnerships
- Social Media
- Marketing Data
- MCP
website: https://collabfeed.io/
---
