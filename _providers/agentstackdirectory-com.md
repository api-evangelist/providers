---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server at https://agentstackdirectory.com/mcp (Streamable HTTP, POST only, protocol version 2025-06-18). The server card indicates no authentication required and lists a '
  name: Agent Stack Directory MCP Server
  slug: agentstackdirectory-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/agentstackdirectory-com/llms/agentstackdirectory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentstackdirectory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentstackdirectory-com/well-known/agentstackdirectory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentstackdirectory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentstackdirectory-com/hosts/agentstackdirectory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentstackdirectory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentstackdirectory-com/vendors/agentstackdirectory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentstackdirectory-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://agentstackdirectory.com/guides/
- group: auth
  href: https://artifacts.apis.io/agentstackdirectory-com/security/agentstackdirectory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentstackdirectory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentstackdirectory.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentstackdirectory.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentstackdirectory.com/privacy/
- group: other
  href: https://artifacts.apis.io/agentstackdirectory-com/privacy/agentstackdirectory-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentstackdirectory-com-privacy-policy.yml
created: '2026-11-01'
description: Agent Stack Directory is a curated directory of 84 AI agent tools and infrastructure, including cloud browsers, code sandboxes, memory, search APIs, email, payments, voice, and observability. It helps developers discover and compare services for building AI agents, providing up-to-date listings and pricing information.
image: https://agentstackdirectory.com/og/home-84-13.jpg
layout: provider
mcp_servers:
- description: Agent Stack Directory operates a remote Model Context Protocol (MCP) server at https://agentstackdirectory.com/mcp — a Streamable HTTP endpoint (POST only) speaking MCP protocol version 2025-06-18. Th
  name: Agent Stack Directory MCP Server
  slug: agentstackdirectory-com-mcp-yml
modified: '2026-11-01'
name: Agent Stack Directory
nav: Providers
network: true
overview: 'Agent Stack Directory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Directory, Tools, and Infrastructure.


  Agent Stack Directory''s developer surface includes documentation, pricing, and 8 more developer resources.'
plans:
- name: Agent Stack Directory Plans Pricing
  plan_count: 0
  slug: agentstackdirectory-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Agent Stack Directory Rate Limits
  slug: agentstackdirectory-com-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentstackdirectory-com/agentstackdirectory-com-2026-12-08T091853.png
security:
- kind: authentication
  name: Agent Stack Directory Authentication
  slug: agentstackdirectory-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Agent Stack Directory Domain Security
  slug: agentstackdirectory-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentstackdirectory-com
tags:
- Artificial Intelligence
- Agents
- Directory
- Tools
- Infrastructure
website: https://agentstackdirectory.com/
---
