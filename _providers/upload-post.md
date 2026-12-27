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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Upload-Post Agentic Access
  operation_count: 15
  slug: upload-post-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.upload-post.com/api
  baseurl_source: declared
  description: Retrieve impressions and per-post performance metrics.
  name: Upload-Post Analytics API
  slug: upload-post-analytics-api
- baseURL: https://api.upload-post.com/api
  baseurl_source: declared
  description: Publish video, photo, and text content to social platforms.
  name: Upload-Post Upload API
  slug: upload-post-upload-api
- baseURL: https://api.upload-post.com/api
  baseurl_source: declared
  description: Check upload status and retrieve upload history.
  name: Upload-Post Upload Management API
  slug: upload-post-upload-management-api
- baseURL: https://api.upload-post.com/api
  baseurl_source: declared
  description: Manage user profiles and social account linking.
  name: Upload-Post Users API
  slug: upload-post-users-api
artifact_total: 18
collections:
- collection_type: open
  name: Upload-Post Analytics API
  slug: open-upload-post-analytics-api
- collection_type: open
  name: Post Analytics Upload API
  slug: open-upload-post-upload-api
- collection_type: open
  name: Upload-Post Analytics Upload Management API
  slug: open-upload-post-upload-management-api
- collection_type: open
  name: Upload-Post Analytics Users API
  slug: open-upload-post-users-api
- collection_type: open
  name: Upload-Post API
  slug: open-upload-post
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upload-post.com/
- group: other
  href: https://artifacts.apis.io/upload-post/capabilities/upload-post-capability-edges.yml
  title: Upload-Post Business Capability Map
  type: CapabilityMap
  url: capabilities/upload-post-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/upload-post/agentic-access/upload-post-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upload-post-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upload-post/security/upload-post-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upload-post-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/upload-post/authentication/upload-post-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upload-post-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Upload-Post
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upload-post
- group: company
  title: ''
  type: Website
  url: https://www.upload-post.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upload-post.com/
- group: commercial
  href: https://artifacts.apis.io/upload-post/plans/upload-post-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upload-post-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/upload-post/rate-limits/upload-post-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upload-post-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upload-post/finops/upload-post-finops.yml
  title: ''
  type: FinOps
  url: finops/upload-post-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/skill-autoshorts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/upload-post-larry-marketing-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/upload-post-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/skill-autoecom
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/upload-post-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/upload-post-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/upload-post-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/avatar-mix
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/viraloop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upload-post/upload-post-comment-funnel
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.upload-post.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://upload-post.com/.well-known/agent-skills/index.json
created: '2026-06-25'
description: Upload-Post is a universal social media publishing API that lets developers publish videos, photos, and text posts to TikTok, Instagram, YouTube, LinkedIn, Facebook, X (Twitter), Threads, Pinterest, Bluesky, Reddit, Discord, Telegram, and Google Business Profile through a single REST interface, with managed user profiles, OAuth account linking, scheduling, and cross-platform analytics.
finops:
- has_sources: true
  method: generated
  name: Upload-Post Finops
  primary_unit: ''
  service_category: Web and Application Services
  slug: upload-post-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upload-post.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.upload-post.com over HTTP.
  name: Upload-Post MCP Server
  slug: upload-post
modified: '2026-06-25'
name: Upload-Post
nav: Providers
network: true
overview: 'Upload-Post publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Upload API, Upload Management API, and 1 more. Tagged areas include Social Media, Publishing, Video, Content, and Cross-Posting.


  The Upload-Post catalog on APIs.io includes 1 Spectral governance ruleset.


  Upload-Post''s developer surface includes pricing, authentication, documentation, and 21 more developer resources.'
plans:
- name: Upload-Post Plans Pricing
  plan_count: 5
  slug: upload-post-plans-pricing
- name: Upload-Post Price Estimates
  plan_count: 0
  slug: upload-post-price-estimates
random_paper: 24
rate_limits:
- limit_count: 17
  name: Upload-Post Rate Limits
  slug: upload-post-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Upload-Post API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 1
  slug: upload-post-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 35.3
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upload-post/upload-post-2026-09-02T165043.png
security:
- kind: authentication
  name: Upload-Post Authentication
  slug: upload-post-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Upload-Post Domain Security
  slug: upload-post-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upload-post
tags:
- Social Media
- Publishing
- Video
- Content
- Cross-Posting
website: https://www.upload-post.com/
---
