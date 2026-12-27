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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yank Agentic Access
  operation_count: 1
  slug: yank-info-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://yank.info
  baseurl_source: declared
  description: Yanks and their lines, as stored.
  name: Yank Library API
  slug: yank-info-library-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/yank-info/data-model/yank-info-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yank-info-data-model.yml
- group: agent
  href: https://artifacts.apis.io/yank-info/agentic-access/yank-info-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yank-info-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yank-info/rules/yank-info-rules.yml
  title: ''
  type: Spectral
  url: rules/yank-info-rules.yml
- group: design
  href: https://artifacts.apis.io/yank-info/vocabulary/yank-info-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yank-info-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yank-info/conformance/yank-info-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yank-info-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yank-info/mcp/yank-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yank-info-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yank-info/well-known/yank-info-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yank-info-well-known.yml
- group: other
  href: https://artifacts.apis.io/yank-info/hosts/yank-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yank-info-hosts.yml
- group: other
  href: https://artifacts.apis.io/yank-info/vendors/yank-info-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yank-info-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yank-info/security/yank-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yank-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yank.info/
- group: docs
  title: ''
  type: Documentation
  url: https://yank.info/about
- group: docs
  title: ''
  type: APIReference
  url: https://yank.info/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://yank.info/how-it-works
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yank.info/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yank.info/terms
created: '2026-11-28'
description: Yank is a media‑format tool that lets users turn videos, podcasts, articles, filings or documents into concise, source‑backed “cards”. By extracting five notable lines from any content and linking each to its original source, Yank helps users save, share and reference the most valuable information without losing context. The service supports a wide range of media types and provides AI‑generated summaries that remain tied to the underlying evidence, ensuring transparency and verifiability.
image: https://yank.info/opengraph-image?48064314d9de7150
json_schemas:
- name: Yank
  property_count: 0
  slug: yank-info-yank
layout: provider
mcp_servers:
- description: Remote MCP server at yank.info.
  name: Yank MCP Server
  slug: yank-info-mcp-yml
modified: '2026-11-28'
name: Yank
nav: Providers
network: true
overview: 'Yank publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Library API. Tagged areas include Media, Tool, Content, Summarization, and Artificial Intelligence.


  The Yank catalog on APIs.io includes 1 Spectral governance ruleset.


  Yank''s developer surface includes documentation, API reference, getting-started guide, and 13 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Yank API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: yank-info-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 30.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 14.0
    discoverability: 78.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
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
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Yank Domain Security
  slug: yank-info-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yank-info
tags:
- Media
- Tool
- Content
- Summarization
- Artificial Intelligence
website: https://yank.info/
---
