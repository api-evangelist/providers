---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Batch AI photo enhancer API allowing upload of up to 300 photos, selection of presets, preview of three images, and download of enhanced ZIP in 2K, 4K, or 8K.
  name: AIEnhancer API
  slug: aienhancer-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/aienhancer-pro/plans/aienhancer-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aienhancer-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aienhancer-pro/llms/aienhancer-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aienhancer-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/aienhancer-pro/mcp/aienhancer-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aienhancer-pro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aienhancer-pro/well-known/aienhancer-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aienhancer-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/aienhancer-pro/hosts/aienhancer-pro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aienhancer-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/aienhancer-pro/vendors/aienhancer-pro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aienhancer-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aienhancer.pro/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aienhancer.pro/support
- group: start
  title: ''
  type: SignUp
  url: https://aienhancer.pro/sign-up?callbackUrl=%2F%23studio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aienhancer.pro/privacy-policy
- group: auth
  href: https://artifacts.apis.io/aienhancer-pro/security/aienhancer-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aienhancer-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aienhancer.pro
- group: docs
  title: ''
  type: Documentation
  url: https://aienhancer.pro/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aienhancer.pro/pricing
- group: company
  title: ''
  type: Blog
  url: https://aienhancer.pro/blog
coverage:
  detail: Provider offers documentation in markdown but no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://aienhancer.pro/pricing.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: AIEnhancer.pro offers a batch AI photo enhancer for photographers, allowing users to upload up to 300 photos, select a preset, preview results on three images, and download the enhanced shoot as a ZIP in 2K, 4K, or 8K resolution. The service streamlines post‑production workflows, delivering consistent, high‑quality enhancements across entire shoots with a single preset, and provides a simple web interface for managing and retrieving results.
image: https://aienhancer.pro/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aienhancer.pro requiring an API key.
  name: AIEnhancer.pro MCP Server
  slug: aienhancer-pro-mcp-yml
modified: '2026-12-23'
name: AIEnhancer.pro
nav: Providers
network: true
overview: 'AIEnhancer.pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Photos, Enhancement, Batch, and Photography.


  AIEnhancer.pro''s developer surface includes support, signup flow, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: AIEnhancer.pro Plans Pricing
  plan_count: 16
  slug: aienhancer-pro-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AIEnhancer.pro Domain Security
  slug: aienhancer-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aienhancer-pro
tags:
- Artificial Intelligence
- Photos
- Enhancement
- Batch
- Photography
website: https://aienhancer.pro
---
