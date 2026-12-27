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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.xairos.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/xairos/security/xairos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xairos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xairos.com/
- group: agent
  href: https://artifacts.apis.io/xairos/llms/xairos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xairos-llms.txt
- group: agent
  href: https://artifacts.apis.io/xairos/mcp/xairos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xairos-mcp.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xairos/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/xairos2
created: '2026-07-17'
description: Xairos Systems is a Techstars-backed company building quantum time transfer (QTT) technology - a space-based, quantum-resilient global timing and synchronization system positioned as a secure alternative to GPS for positioning, navigation, and timing (PNT). The company targets sub-nanosecond accuracy while mitigating GPS jamming and spoofing, serving critical infrastructure sectors such as transportation, finance, data centers, and power grids. Xairos publishes no first-party developer API, but its site ships an llms.txt and a live Wix Site MCP endpoint for agentic access to public site content.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xairos.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.xairos.com over HTTP; 9 tools listed.
  name: Xairos MCP Server
  slug: xairos-site
modified: '2026-10-06'
name: Xairos
nav: Providers
network: true
overview: Xairos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum, Timing, Synchronization, and PNT.
random_paper: 22
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xairos/xairos-2026-09-02T171057.png
security:
- kind: domain-security
  name: Xairos Domain Security
  slug: xairos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xairos
tags:
- Company
- Quantum
- Timing
- Synchronization
- PNT
- GPS Alternative
- Critical Infrastructure
website: https://www.xairos.com/
---
