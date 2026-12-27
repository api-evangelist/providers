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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.buzzlytics.io
  baseurl_source: declared
  description: REST API (base https://api.buzzlytics.io/v2, X-API-KEY header) to pull public TikTok, Instagram Reels, YouTube Shorts, X and Facebook creator stats, start scrapes and poll tasks, and read projects, ro
  name: Buzzlytics API
  slug: buzzlytics-io-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/buzzlytics-io/rate-limits/buzzlytics-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buzzlytics-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buzzlytics-io/plans/buzzlytics-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buzzlytics-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/rules/buzzlytics-io-rules.yml
  title: ''
  type: Spectral
  url: rules/buzzlytics-io-rules.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/json-ld/buzzlytics-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/buzzlytics-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/vocabulary/buzzlytics-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buzzlytics-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/buzzlytics-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/data-model/buzzlytics-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buzzlytics-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/conventions/buzzlytics-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buzzlytics-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/buzzlytics-io/authentication/buzzlytics-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buzzlytics-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/lifecycle/buzzlytics-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buzzlytics-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/errors/buzzlytics-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buzzlytics-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buzzlytics-io/conformance/buzzlytics-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buzzlytics-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/buzzlytics-io/overlays/buzzlytics-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buzzlytics-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/buzzlytics-io/llms/buzzlytics-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buzzlytics-io-llms.txt
- group: build
  href: https://artifacts.apis.io/buzzlytics-io/mcp/buzzlytics-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/buzzlytics-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/buzzlytics-io/mcp/buzzlytics-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buzzlytics-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buzzlytics-io/well-known/buzzlytics-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buzzlytics-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/buzzlytics-io/hosts/buzzlytics-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/buzzlytics-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/buzzlytics-io/integrations/buzzlytics-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/buzzlytics-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/buzzlytics-io/vendors/buzzlytics-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/buzzlytics-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/buzzlytics-io/security/buzzlytics-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/buzzlytics-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/buzzlytics-io/security/buzzlytics-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buzzlytics-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buzzlytics-io/security/buzzlytics-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buzzlytics-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buzzlytics.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.buzzlytics.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.buzzlytics.io/
- group: operate
  title: ''
  type: Support
  url: https://www.buzzlytics.io/support
- group: company
  title: ''
  type: Blog
  url: https://www.buzzlytics.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buzzlytics.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.buzzlytics.io/auth?plan=starter
- group: start
  title: ''
  type: Login
  url: https://www.buzzlytics.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buzzlytics.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buzzlytics.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.buzzlytics.io/security
created: '2026-12-24'
description: Buzzlytics is a short-form video analytics platform for agencies, brands, talent managers and clip teams. It tracks public TikTok, Instagram Reels, YouTube Shorts, X, Facebook, Threads, Snapchat and Bluesky accounts, keeping per-profile history and serving live, branded client dashboards, campaign and influencer reports, comment sentiment and creator discovery. Developers can reach the same data through the Buzzlytics REST API (api.buzzlytics.io/v2, X-API-KEY authentication) and a remote MCP connector for Claude, ChatGPT and other AI assistants.
image: https://www.buzzlytics.io/og-image.png
json_schemas:
- name: PostV2TiktokRequest
  property_count: 1
  slug: buzzlytics-io-post-v2-tiktok-request
jsonld:
- class_count: 1
  name: Buzzlytics Io Context
  property_count: 1
  slug: buzzlytics-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.buzzlytics.io over streamable HTTP requiring OAuth; 37 tools listed.
  name: Buzzlytics MCP Server
  slug: buzzlytics
modified: '2026-12-24'
name: Buzzlytics
nav: Providers
network: true
overview: 'Buzzlytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Social Media, TikTok, and Influencer Marketing.


  The Buzzlytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Buzzlytics'' developer surface includes authentication, documentation, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Buzzlytics Plans Pricing
  plan_count: 5
  slug: buzzlytics-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Buzzlytics Rate Limits
  slug: buzzlytics-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Buzzlytics API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: buzzlytics-io-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.29
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Buzzlytics Authentication
  slug: buzzlytics-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Buzzlytics Domain Security
  slug: buzzlytics-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Buzzlytics Vulnerability Disclosure
  slug: buzzlytics-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Buzzlytics Trust Center
  slug: buzzlytics-io-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: scrape-tiktok-creator
  slug: buzzlytics-io-scrape-tiktok-creator
  url: https://artifacts.apis.io/buzzlytics-io/skills/buzzlytics-io-scrape-tiktok-creator.md
slug: buzzlytics-io
tags:
- Company
- Analytics
- Social Media
- TikTok
- Influencer Marketing
- Creator Analytics
- Short-Form Video
- MCP
website: https://www.buzzlytics.io/
---
