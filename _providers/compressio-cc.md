---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Server-side image compression for AI agents, powered by Squoosh WASM codecs on Cloudflare Workers. Endpoints compress, convert, optimize and inspect images, plus a health check and an MCP (JSON-RPC) e
  name: CompressIO API
  slug: compressio-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/compressio-cc/rate-limits/compressio-cc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compressio-cc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/compressio-cc/plans/compressio-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compressio-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compressio-cc/conventions/compressio-cc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compressio-cc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/compressio-cc/authentication/compressio-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compressio-cc-authentication.yml
- group: agent
  href: https://artifacts.apis.io/compressio-cc/mcp/compressio-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compressio-cc-mcp.yml
- group: other
  href: https://artifacts.apis.io/compressio-cc/hosts/compressio-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compressio-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/compressio-cc/vendors/compressio-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compressio-cc-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tally.so/llms.txt
- group: auth
  href: https://artifacts.apis.io/compressio-cc/security/compressio-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compressio-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compressio.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://api.compressio.cc/
- group: commercial
  title: ''
  type: Pricing
  url: https://ko-fi.com/yugutou/shop
- group: operate
  title: ''
  type: Support
  url: https://tally.so/r/PdW5lx
created: '2026-11-04'
description: CompressIO (compressio.cc) is a free, browser-based image toolkit with tools to compress images to a target file size, convert between JPG, PNG and WebP (and decode HEIC/AVIF), crop, resize, rotate, batch-process, remove backgrounds with AI and erase watermarks. Its API at api.compressio.cc does server-side image compression for AI agents, using Squoosh WASM codecs on Cloudflare Workers. It has REST endpoints (/api/v1/compress, /convert, /optimize, /inspect, /health) and a Model Context Protocol endpoint at /mcp. Anonymous use is 20 images a day per IP, up to 10MB, and API keys are sold through Ko-fi.
image: https://compressio.cc/favicon.svg
json_schemas:
- name: Compressio Cc Mcp Tools List
  property_count: 0
  slug: compressio-cc-mcp-tools-list
layout: provider
mcp_servers:
- description: Official hosted MCP server for the CompressIO image API, advertised on https://api.compressio.cc/ ("Point your MCP client at https://api.compressio.cc/mcp and call compress_image") and published in th
  name: CompressIO MCP Server
  slug: compressio-mcp-server
modified: '2026-11-04'
name: CompressIO
nav: Providers
network: true
overview: 'CompressIO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Compression, Image Conversion, Image Processing, and MCP.


  CompressIO''s developer surface includes authentication, API reference, documentation, pricing, support, and 8 more developer resources.'
plans:
- name: CompressIO Plans Pricing
  plan_count: 2
  slug: compressio-cc-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: CompressIO Rate Limits
  slug: compressio-cc-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 20.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CompressIO Authentication
  slug: compressio-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CompressIO Domain Security
  slug: compressio-cc-domain-security
  summary_line: TLSv1.3
slug: compressio-cc
tags:
- Company
- Image Compression
- Image Conversion
- Image Processing
- MCP
- AI Agents
- WebAssembly
website: https://compressio.cc/
---
