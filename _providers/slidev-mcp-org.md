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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Slidev MCP tools as documented
  name: Slidev MCP API
  slug: slidev-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/slidev-mcp-org/llms/slidev-mcp-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidev-mcp-org-llms.txt
- group: other
  href: https://artifacts.apis.io/slidev-mcp-org/hosts/slidev-mcp-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slidev-mcp-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/slidev-mcp-org/vendors/slidev-mcp-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slidev-mcp-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slidev-mcp-org/security/slidev-mcp-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidev-mcp-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidev-mcp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://slidev-mcp.org/guide/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://slidev-mcp.org/reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://slidev-mcp.org/guide/getting-started
- group: operate
  title: ''
  type: Support
  url: https://slidev-mcp.org/impressum
created: '2026-11-24'
description: Slidev MCP provides AI‑powered presentation generation built on the Slidev framework and the Model Context Protocol. Users can connect an LLM assistant, describe desired slide content, and receive a shareable presentation link without installing software or managing API keys. The service is operated by LatentSpace Labs GmbH and offers integrations for Claude, Cursor, VS Code, and other tools, emphasizing privacy, zero data egress, and containerized execution.
layout: provider
modified: '2026-11-24'
name: Slidev MCP
nav: Providers
network: true
overview: 'Slidev MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Slidev, LLM, and Low-Code.


  Slidev MCP''s developer surface includes documentation, API reference, getting-started guide, support, and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slidev MCP Domain Security
  slug: slidev-mcp-org-domain-security
  summary_line: TLSv1.3
slug: slidev-mcp-org
tags:
- Artificial Intelligence
- Presentation
- Slidev
- LLM
- Low-Code
website: https://slidev-mcp.org/
---
