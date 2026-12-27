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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/uncropai-net/plans/uncropai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uncropai-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/uncropai-net/llms/uncropai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uncropai-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/uncropai-net/mcp/uncropai-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uncropai-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uncropai-net/well-known/uncropai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uncropai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/uncropai-net/hosts/uncropai-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uncropai-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/uncropai-net/vendors/uncropai-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uncropai-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uncropai.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://uncropai.net/support
- group: start
  title: ''
  type: SignUp
  url: https://uncropai.net/sign-up?callbackUrl=%2F%23editor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uncropai.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://uncropai.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://uncropai.net/blog
- group: auth
  href: https://artifacts.apis.io/uncropai-net/security/uncropai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uncropai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uncropai.net
- group: docs
  title: ''
  type: Documentation
  url: https://uncropai.net/llms.txt
coverage:
  checked: '2026-12-23'
  detail: Provider documentation is HTML without a discoverable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://uncropai.net
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Uncrop AI provides an AI‑powered image extension service that intelligently expands photos beyond their original borders. Users can upload a portrait, square or any image and select a target frame such as 16:9 or 9:16; the platform generates a seamless extension while preserving the original pixels. The tool is useful for creating social‑media stories, adapting images for different aspect ratios, and enhancing visual content without cropping.
image: https://uncropai.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at uncropai.net.
  name: Uncrop AI MCP Server
  slug: uncropai-net-mcp-yml
modified: '2026-12-23'
name: Uncrop AI
nav: Providers
network: true
overview: 'Uncrop AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Processing, Photo Editing, Aspect Ratio, and Uncrop AI.


  Uncrop AI''s developer surface includes support, signup flow, pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Uncrop AI Plans Pricing
  plan_count: 9
  slug: uncropai-net-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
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
  name: Uncrop AI Domain Security
  slug: uncropai-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uncropai-net
tags:
- Artificial Intelligence
- Image Processing
- Photo Editing
- Aspect Ratio
- Uncrop AI
- Company
website: https://uncropai.net
---
