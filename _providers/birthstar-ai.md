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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/birthstar-ai/llms/birthstar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/birthstar-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/birthstar-ai/mcp/birthstar-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/birthstar-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/birthstar-ai/hosts/birthstar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/birthstar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/birthstar-ai/vendors/birthstar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/birthstar-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.birthstar.ai/privacy
- group: auth
  href: https://artifacts.apis.io/birthstar-ai/security/birthstar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birthstar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://birthstar.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.birthstar.ai/
- group: operate
  title: ''
  type: Support
  url: https://wa.me/918546948448
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/birthstar.ai/
- group: other
  href: https://artifacts.apis.io/birthstar-ai/privacy/birthstar-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/birthstar-ai-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Provider documentation at https://mcp.birthstar.ai/ contains no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://mcp.birthstar.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Birthstar provides Vedic astrology services via WhatsApp, allowing users to obtain their birth chart and receive personalized readings on career, marriage, finance, and timing. The platform emphasizes computed, not guessed, analyses and offers readings starting at ₹499. It aims to make traditional astrology accessible through modern messaging.
image: https://birthstar.ai/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.birthstar.ai.
  name: Birthstar MCP Server
  slug: birthstar-ai-mcp-yml
modified: '2026-11-02'
name: Birthstar
nav: Providers
network: true
overview: 'Birthstar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Vedic, WhatsApp, Birth Chart, and Personal Readings.


  Birthstar''s developer surface includes support and 10 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Birthstar Domain Security
  slug: birthstar-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: birthstar-ai
tags:
- Astrology
- Vedic
- WhatsApp
- Birth Chart
- Personal Readings
- Company
website: https://birthstar.ai/
---
