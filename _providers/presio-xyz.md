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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Presio Agentic Access
  operation_count: 1
  slug: presio-xyz-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Presio PDF presentation API
  name: Presio API
  slug: presio-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/presio-xyz/agentic-access/presio-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/presio-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/presio-xyz/rules/presio-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/presio-xyz-rules.yml
- group: agent
  href: https://artifacts.apis.io/presio-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/presio-xyz/conformance/presio-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/presio-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/presio-xyz/llms/presio-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/presio-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/presio-xyz/mcp/presio-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/presio-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/presio-xyz/well-known/presio-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/presio-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/presio-xyz/hosts/presio-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/presio-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/presio-xyz/vendors/presio-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/presio-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/presio-xyz/security/presio-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presio-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://presio.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://presio.xyz/api.md
- group: docs
  title: ''
  type: APIReference
  url: https://presio.xyz/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://presio.xyz/api.md
- group: agent
  title: ''
  type: llms
  url: https://presio.xyz/llms.txt
created: '2026-11-21'
description: Presio provides a web-based platform for presenting PDF slide decks with a controller window and mirrored viewer. Users can upload PDFs, navigate slides, add speaker notes, embed media, and share live sessions via a short code. The service works locally by default, with optional cloud sync, and offers AI agent integration through llms.txt and an OpenAPI spec for developers.
image: https://presio.ch/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at presio.ch.
  name: Presio MCP Server
  slug: presio-xyz-mcp-yml
modified: '2026-11-21'
name: Presio
nav: Providers
network: true
overview: 'Presio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PDF, Presentation, Collaboration, and Artificial Intelligence.


  The Presio catalog on APIs.io includes 1 Spectral governance ruleset.


  Presio''s developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Presio API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: presio-xyz-rules
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Presio Domain Security
  slug: presio-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: presentation
  slug: presio-xyz-presentation
  url: https://artifacts.apis.io/presio-xyz/skills/presio-xyz-presentation.md
slug: presio-xyz
tags:
- Company
- PDF
- Presentation
- Collaboration
- Artificial Intelligence
website: https://presio.xyz/
---
