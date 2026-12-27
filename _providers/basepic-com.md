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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: BasePic Agentic Access
  operation_count: 4
  slug: basepic-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: Upload an image, edit it, and get shareable links. Free, no API key.
  name: BasePic API
  slug: basepic-api
- baseURL: https://basepic.com
  baseurl_source: declared
  description: The Images API from BasePic — 3 operation(s) for images.
  name: BasePic Images API
  slug: basepic-com-images-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/basepic-com/capabilities/basepic-com-capability-edges.yml
  title: BasePic Business Capability Map
  type: CapabilityMap
  url: capabilities/basepic-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/basepic-com/well-known/basepic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/basepic-com-security.txt
- group: agent
  href: https://artifacts.apis.io/basepic-com/well-known/basepic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/basepic-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/basepic-com/agentic-access/basepic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/basepic-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/basepic-com/rules/basepic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/basepic-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/basepic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/basepic-com/errors/basepic-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/basepic-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/basepic-com/conformance/basepic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/basepic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/basepic-com/llms/basepic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/basepic-com-llms.txt
- group: other
  href: https://artifacts.apis.io/basepic-com/hosts/basepic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/basepic-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/basepic-com/security/basepic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basepic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://basepic.com
- group: docs
  title: ''
  type: Documentation
  url: https://basepic.com/
- group: docs
  title: ''
  type: APIReference
  url: https://basepic.com/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://basepic.com/mcp
- group: agent
  href: https://artifacts.apis.io/basepic-com/mcp/basepic-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/basepic-com-hosted-mcp.yml
created: '2026-10-26'
description: BasePic provides free image, video and file hosting services with direct links. Users can upload files up to 2 GB without registration, receiving short shareable URLs and direct download links. The platform offers tools such as image resizing, HEIC conversion, video compression, and document scanning, all performed in-browser without watermarks or sign‑up requirements.
image: https://basepic.com/og.png
layout: provider
mcp_servers:
- description: Hosted MCP server, Streamable HTTP, no key (registry com.basepic/basepic)
  name: BasePic MCP Server
  slug: mcp
modified: '2026-10-26'
name: BasePic
nav: Providers
network: true
overview: 'BasePic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Images API, and 1 more. Tagged areas include Company, Image Hosting, File Sharing, Video Hosting, and No Sign Up.


  The BasePic catalog on APIs.io includes 1 Spectral governance ruleset.


  BasePic''s developer surface includes documentation, API reference, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: BasePic API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: basepic-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/basepic-com/basepic-com-2026-11-03T121550.png
security:
- kind: domain-security
  name: BasePic Domain Security
  slug: basepic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: image-management
  slug: basepic-com-image-management
  url: https://artifacts.apis.io/basepic-com/skills/basepic-com-image-management.md
slug: basepic-com
tags:
- Company
- Image Hosting
- File Sharing
- Video Hosting
- No Sign Up
website: https://basepic.com
---
