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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Samplecut Agentic Access
  operation_count: 1
  slug: samplecut-app-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.samplecut.app
  baseurl_source: declared
  description: The Downloads API from Samplecut — 1 operation(s) for downloads.
  name: Samplecut Downloads API
  slug: samplecut-app-downloads-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/samplecut-app/agentic-access/samplecut-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samplecut-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/samplecut-app/rules/samplecut-app-rules.yml
  title: ''
  type: Spectral
  url: rules/samplecut-app-rules.yml
- group: design
  href: https://artifacts.apis.io/samplecut-app/json-ld/samplecut-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/samplecut-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/samplecut-app/vocabulary/samplecut-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/samplecut-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/samplecut-app/data-model/samplecut-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samplecut-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/samplecut-app/errors/samplecut-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samplecut-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samplecut-app/conformance/samplecut-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samplecut-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/samplecut-app/llms/samplecut-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samplecut-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/samplecut-app/mcp/samplecut-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/samplecut-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/samplecut-app/well-known/samplecut-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samplecut-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/samplecut-app/hosts/samplecut-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samplecut-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/samplecut-app/vendors/samplecut-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/samplecut-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samplecut.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://samplecut.app/guides
- group: docs
  title: ''
  type: APIReference
  url: https://samplecut.app/developers
- group: auth
  href: https://artifacts.apis.io/samplecut-app/security/samplecut-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samplecut-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://samplecut.app/
created: '2026-11-23'
description: Samplecut is a web‑based service that lets users paste a YouTube, TikTok, Instagram or SoundCloud link, select any portion of the audio waveform, and download the result as a high‑quality WAV or MP3 file. The tool is free, requires no signup, and runs entirely in the browser, making it easy to extract audio snippets from popular social‑media videos without installing software. It targets creators, podcasters, and anyone needing quick audio clips from online videos.
image: https://samplecut.app/og
json_schemas:
- name: DownloadRequest
  property_count: 6
  slug: samplecut-app-download-request
- name: Download
  property_count: 11
  slug: samplecut-app-download
jsonld:
- class_count: 2
  name: Samplecut App Context
  property_count: 14
  slug: samplecut-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.samplecut.app.
  name: Samplecut MCP Server
  slug: samplecut-app-mcp-yml
modified: '2026-11-23'
name: Samplecut
nav: Providers
network: true
overview: 'Samplecut publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Downloads API. Tagged areas include Video To Audio, YouTube, TikTok, Instagram, and SoundCloud.


  The Samplecut catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Samplecut''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Samplecut API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: samplecut-app-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Samplecut Domain Security
  slug: samplecut-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: samplecut-app
tags:
- Video To Audio
- YouTube
- TikTok
- Instagram
- SoundCloud
website: https://samplecut.app/
---
