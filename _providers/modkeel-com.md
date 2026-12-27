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
    auth_clarity: false
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Modkeel provides a Minecraft modding companion and an MCP server for AI assistants. Documentation is available at the guides section.
  name: Modkeel API
  slug: modkeel-api
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/modkeel-com/cli/modkeel-com-cli.yml
  title: ''
  type: CLI
  url: cli/modkeel-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/modkeel-com/llms/modkeel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modkeel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/modkeel-com/mcp/modkeel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modkeel-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modkeel-com/well-known/modkeel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modkeel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/modkeel-com/hosts/modkeel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modkeel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/modkeel-com/vendors/modkeel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modkeel-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Modkeel
- group: docs
  title: ''
  type: Documentation
  url: https://modkeel.com/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Modkeel/app/releases/latest
- group: auth
  href: https://artifacts.apis.io/modkeel-com/security/modkeel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modkeel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modkeel.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modkeel.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modkeel.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://modkeel.com/support/
- group: company
  title: ''
  type: About
  url: https://modkeel.com/about/
coverage:
  checked: '2026-11-19'
  detail: Modkeel offers only a Minecraft modding companion and MCP server without a public API surface.
  evidence:
  - status: 200
    url: https://modkeel.com/guides/
  reason: tenant-only
  state: none
created: '2026-11-19'
description: Modkeel provides free, open‑source tooling for modded Minecraft, including the Modkeel Companion that backs up worlds, identifies crashing mods, and offers one‑click fixes. It also offers a CLI, a lab that runs automated crash analysis, and an MCP server (https://api.modkeel.com/mcp) for AI assistants to query mod data. The project is built by independent developer Juan Zabala and hosted on GitHub.
image: https://modkeel.com/img/og.png
json_schemas:
- name: PostV1DiagnoseRequest
  property_count: 1
  slug: modkeel-com-post-v1-diagnose-request
- name: PostV2VersionFilesRequest
  property_count: 2
  slug: modkeel-com-post-v2-version-files-request
jsonld:
- class_count: 2
  name: Modkeel Com Context
  property_count: 3
  slug: modkeel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.modkeel.com.
  name: Modkeel MCP Server
  slug: modkeel-com-mcp-yml
modified: '2026-11-19'
name: Modkeel
nav: Providers
network: true
overview: 'Modkeel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Minecraft, Modding, Open Source, Tooling, and Backup.


  The Modkeel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Modkeel''s developer surface includes CLI, documentation, changelog, support, and 11 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Modkeel API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: modkeel-com-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 19.0
  previous_composite: 22.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Modkeel Domain Security
  slug: modkeel-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: modkeel-com
tags:
- Minecraft
- Modding
- Open Source
- Tooling
- Backup
website: https://modkeel.com/
---
