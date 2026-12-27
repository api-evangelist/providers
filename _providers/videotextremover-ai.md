---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for removing burned‑in subtitles, captions, titles, timestamps, and watermarks from MP4/MOV videos up to 1080p via MCP.
  name: Video Text Remover API
  slug: video-text-remover-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/videotextremover-ai/plans/videotextremover-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videotextremover-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/videotextremover-ai/llms/videotextremover-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videotextremover-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/videotextremover-ai/mcp/videotextremover-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/videotextremover-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/videotextremover-ai/hosts/videotextremover-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videotextremover-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/videotextremover-ai/vendors/videotextremover-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videotextremover-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/videotextremover-ai/packages/videotextremover-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/videotextremover-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/videotextremover-ai/packages/videotextremover-ai-packages.yml
  title: ''
  type: Packages
  url: packages/videotextremover-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/videotextremover-ai/security/videotextremover-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videotextremover-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videotextremover.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://videotextremover.ai/.well-known/mcp.json
- group: commercial
  title: ''
  type: Pricing
  url: https://videotextremover.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videotextremover.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videotextremover.ai/privacy
coverage:
  checked: '2026-12-16'
  detail: The provider's documentation pages are HTML rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://videotextremover.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: VideoTextRemover.ai provides an AI-powered service that removes burned‑in subtitles, captions, titles, timestamps, and watermarks from MP4 and MOV video files up to 1080p resolution. Users can process videos directly through the online tool, with a free allowance of 30 seconds per month, and integrate the service via the MCP (Multi‑Channel Platform) for automated workflows. The platform emphasizes privacy, does not store uploaded videos, and offers a public MCP endpoint for developers.
image: https://videotextremover.ai/opengraph-image
layout: provider
mcp_servers:
- description: ''
  name: VideoTextRemover.ai MCP & Video Erase API MCP Server
  slug: videotextremover-ai-mcp-yml
modified: '2026-12-16'
name: VideoTextRemover.ai MCP & Video Erase API
nav: Providers
network: true
overview: 'VideoTextRemover.ai MCP & Video Erase API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Subtitles, and Watermark.


  VideoTextRemover.ai MCP & Video Erase API''s developer surface includes documentation, pricing, and 11 more developer resources.'
plans:
- name: VideoTextRemover.ai MCP & Video Erase API Plans Pricing
  plan_count: 6
  slug: videotextremover-ai-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VideoTextRemover.ai MCP & Video Erase API Domain Security
  slug: videotextremover-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: videotextremover-ai
tags:
- Company
- Video
- Artificial Intelligence
- Subtitles
- Watermark
website: https://videotextremover.ai/
---
