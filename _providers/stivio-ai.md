---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/stivio-ai/security/stivio-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stivio-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/stivio-ai/llms/stivio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stivio-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/stivio-ai/mcp/stivio-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stivio-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/stivio-ai/well-known/stivio-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stivio-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/stivio-ai/well-known/stivio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stivio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stivio-ai/hosts/stivio-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stivio-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/stivio-ai/vendors/stivio-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stivio-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stivio-ai/security/stivio-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stivio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stivio-ai/security/stivio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stivio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stivio.ai/
- group: operate
  title: ''
  type: Support
  url: https://stivio.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stivio.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stivio.ai/terms
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://stivio.ai/api/mcp
  - status: 200
    url: https://stivio.ai/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Stivio provides an online AI-powered image-to-video generation service that transforms a single photo into a high‑definition moving video. Users upload an image, describe the desired motion in plain English, and the platform renders an MP4 clip within minutes. The tool is marketed for product shots, portraits, old photos, and creative content, offering free first‑video generation, credit‑based pricing, and automatic refunds for failed runs. Stivio aims to simplify video creation without requiring editing skills, software installation, or extensive learning curves.
image: https://stivio.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at stivio.ai.
  name: Stivio MCP Server
  slug: stivio-ai-mcp-yml
modified: '2026-11-26'
name: Stivio
nav: Providers
network: true
overview: 'Stivio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image-to-Video, Media Generation, Creative Tools, and Software-as-a-Service.


  Stivio''s developer surface includes support and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stivio Domain Security
  slug: stivio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stivio Vulnerability Disclosure
  slug: stivio-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stivio-ai
tags:
- Artificial Intelligence
- Image-to-Video
- Media Generation
- Creative Tools
- Software-as-a-Service
website: https://stivio.ai/
---
