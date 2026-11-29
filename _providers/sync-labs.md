---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sync Labs Agentic Access
  operation_count: 10
  slug: sync-labs-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: Official Python SDK for integrating the Sync Labs lip-sync API into Python applications. Supports Python 3.8+. Install via pip install syncsdk.
  name: Sync Labs Python SDK
  slug: sync-labs-python-sdk
- description: Official TypeScript/Node.js SDK for integrating the Sync Labs API. Supports Node.js 18+. Install via npm install @sync.so/sdk.
  name: Sync Labs TypeScript SDK
  slug: sync-labs-typescript-sdk
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Uploaded asset management
  name: Sync Labs Assets API
  slug: sync-labs-assets-api
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Batch processing multiple videos
  name: Sync Labs Batch API
  slug: sync-labs-batch-api
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Lip-sync video generation operations
  name: Sync Labs Generate API
  slug: sync-labs-generate-api
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Available AI model listing
  name: Sync Labs Models API
  slug: sync-labs-models-api
artifact_total: 24
collections:
- collection_type: open
  name: Sync Labs Assets API
  slug: open-sync-labs-assets-api
- collection_type: open
  name: Sync Labs Assets Batch API
  slug: open-sync-labs-batch-api
- collection_type: open
  name: Sync Labs Assets Generate API
  slug: open-sync-labs-generate-api
- collection_type: open
  name: Sync Labs Assets Models API
  slug: open-sync-labs-models-api
- collection_type: open
  name: Sync Labs API
  slug: open-sync-labs
common:
- group: commercial
  href: https://artifacts.apis.io/sync-labs/plans/sync-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sync-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sync-labs/rate-limits/sync-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sync-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sync-labs/finops/sync-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/sync-labs-finops.yml
- group: other
  href: https://artifacts.apis.io/sync-labs/capabilities/sync-labs-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sync-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sync-labs/agentic-access/sync-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sync-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sync-labs/security/sync-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sync-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sync-labs/authentication/sync-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sync-labs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synchronicity-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synclabs-ai
- group: company
  title: ''
  type: Website
  url: https://sync.so
- group: docs
  title: ''
  type: Documentation
  url: https://sync.so/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://sync.so/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://sync.so/pricing
- group: auth
  title: ''
  type: API Keys
  url: https://sync.so/settings/api-keys
- group: start
  title: ''
  type: Signup
  url: https://sync.so/sign-up
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@sync.so
- group: other
  title: ''
  type: Y Combinator
  url: https://www.ycombinator.com/companies/sync-2
- group: agent
  title: ''
  type: LlmsText
  url: https://sync.so/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://sync.so/blog/rss.xml
created: '2026-05-03'
description: Sync Labs (sync.so) provides a suite of studio-grade AI lip-sync and visual dubbing APIs. Their technology synchronizes video lip movements with any audio track using state-of-the-art models, enabling professional video dubbing, content localization, and personalized video generation at scale. Models include sync-3, lipsync-2-pro, lipsync-2, lipsync-1.9, and react-1, with support for batch processing (up to 500 videos), webhooks, Python and TypeScript SDKs, Adobe Premiere plugin, and ComfyUI integration. Backed by Y Combinator.
examples:
- key_count: 6
  name: Sync Labs Create Generation Example
  slug: sync-labs-create-generation-example
finops:
- has_sources: true
  method: generated
  name: Sync Labs Finops
  primary_unit: ''
  service_category: AI Infrastructure / Media Generation
  slug: sync-labs-finops
  template: false
image: https://sync.so/favicon.ico
json_schemas:
- name: Sync Labs Generation
  property_count: 9
  slug: sync-labs-generation
json_structures:
- name: Sync Labs Generation Structure
  property_count: 0
  slug: sync-labs-generation-structure
jsonld:
- class_count: 0
  name: Sync Labs Context
  property_count: 22
  slug: sync-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sync.so over HTTP.
  name: Sync Labs MCP Server
  slug: sync-labs
modified: '2026-05-19'
name: Sync Labs
nav: Providers
network: true
overview: 'Sync Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Batch API, Generate API, and 3 more. Tagged areas include Artificial Intelligence, Content Localization, Dubbing, Lip Sync, and Media.


  The Sync Labs catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sync Labs'' developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, engineering blog, and 13 more developer resources.'
plans:
- name: Sync Labs Plans Pricing
  plan_count: 5
  slug: sync-labs-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 7
  name: Sync Labs Rate Limits
  slug: sync-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sync Labs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sync-labs-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Sync Labs API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 1
    info: 1
    warn: 5
  slug: sync-labs-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.89
  coverage:
    artifact_dirs: 24
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 61.1
    developer_ergonomics: 35.7
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 35.9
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
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sync-labs/sync-labs-2026-06-20T194835.png
security:
- kind: authentication
  name: Sync Labs Authentication
  slug: sync-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sync Labs Domain Security
  slug: sync-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sync-labs
tags:
- Artificial Intelligence
- Content Localization
- Dubbing
- Lip Sync
- Media
- Video
- Visual AI
website: https://sync.so
---
