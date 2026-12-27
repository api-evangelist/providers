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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) that lets Claude, Codex, Cursor, n8n and other MCP clients submit a YouTube, TikTok, Instagram or Facebook video, poll the clipping job, and coll
  name: OpenShorts.io MCP Server
  slug: openshorts-io-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/openshorts-io/rate-limits/openshorts-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openshorts-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openshorts-io/plans/openshorts-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openshorts-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openshorts-io/changelog/openshorts-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openshorts-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/openshorts-io/conventions/openshorts-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/openshorts-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/openshorts-io/conventions/openshorts-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openshorts-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openshorts-io/authentication/openshorts-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openshorts-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/openshorts-io/errors/openshorts-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/openshorts-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/openshorts-io/conformance/openshorts-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openshorts-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openshorts-io/llms/openshorts-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openshorts-io-llms.txt
- group: build
  href: https://artifacts.apis.io/openshorts-io/mcp/openshorts-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openshorts-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/openshorts-io/hosts/openshorts-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openshorts-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/openshorts-io/integrations/openshorts-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openshorts-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openshorts-io/vendors/openshorts-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openshorts-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openshorts-io/security/openshorts-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openshorts-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openshorts.io/
- group: docs
  title: ''
  type: Documentation
  url: https://openshorts.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://openshorts.io/api#key
- group: commercial
  title: ''
  type: Pricing
  url: https://openshorts.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://openshorts.io/changelog
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/xspring1982/openshorts.io
- group: learn
  title: ''
  type: Tutorials
  url: https://openshorts.io/opensource
- group: company
  title: ''
  type: About
  url: https://openshorts.io/about
- group: operate
  title: ''
  type: Support
  url: https://openshorts.io/contact
- group: start
  title: ''
  type: Login
  url: https://openshorts.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://openshorts.io/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openshorts.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openshorts.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/OpenShortsIO
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@openshortsio
- group: other
  title: ''
  type: Subprocessors
  url: https://openshorts.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://openshorts.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://openshorts.io/privacy
created: '2026-12-25'
description: 'OpenShorts.io is an online AI video clipper built on the MIT-licensed OpenShorts code: paste a YouTube link or upload a long video and get vertical 9:16 Shorts (or 1:1, 4:5 and 16:9 clips) with word-level burned-in captions, titles and scores, ready for YouTube Shorts, TikTok and Instagram Reels. It is an independent deployment run by an individual operator in Germany (not openshorts.app), with a free plan, paid minute-based plans, a hosted MCP server for Claude, Cursor, Codex and n8n authenticated with a personal API key, and a free self-hosted option.'
image: https://openshorts.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at openshorts.io over streamable HTTP requiring an API key; 4 tools listed.
  name: OpenShorts.io MCP Server
  slug: openshorts
modified: '2026-12-25'
name: OpenShorts.io
nav: Providers
network: true
overview: 'OpenShorts.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Video Clipping, and Captions.


  OpenShorts.io''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, signup flow, and 25 more developer resources.'
plans:
- name: OpenShorts.io Plans Pricing
  plan_count: 5
  slug: openshorts-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: OpenShorts.io Rate Limits
  slug: openshorts-io-rate-limits
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 34.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenShorts.io Authentication
  slug: openshorts-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenShorts.io Domain Security
  slug: openshorts-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openshorts-io
tags:
- Company
- Video
- Artificial Intelligence
- Video Clipping
- Captions
- Short-Form Video
- MCP
- Open Source
- Content Creation
website: https://openshorts.io/
---
