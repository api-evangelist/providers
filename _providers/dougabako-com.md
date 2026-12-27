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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dougabako API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Dougabako API
  slug: dougabako-com-api
- baseURL: https://dougabako.com
  baseurl_source: declared
  description: Preflight captions, chapter lengths, measured media and delivery lists. 30 checks per account per day shared with hosted MCP. Resets at midnight in Japan. Payloads up to 128 KiB. Do not send files, UR
  name: Dougabako Openapi API
  slug: dougabako-openapi-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/dougabako-com/rules/dougabako-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dougabako-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dougabako-com/json-ld/dougabako-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dougabako-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dougabako-com/vocabulary/dougabako-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dougabako-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dougabako-com/data-model/dougabako-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dougabako-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dougabako-com/conformance/dougabako-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dougabako-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dougabako-com/llms/dougabako-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dougabako-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dougabako-com/mcp/dougabako-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dougabako-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dougabako-com/well-known/dougabako-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dougabako-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dougabako-com/hosts/dougabako-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dougabako-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dougabako-com/vendors/dougabako-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dougabako-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/dougabako-com/packages/dougabako-com-packages.yml
  title: ''
  type: SDKs
  url: packages/dougabako-com-packages.yml
- group: build
  href: https://artifacts.apis.io/dougabako-com/packages/dougabako-com-packages.yml
  title: ''
  type: Packages
  url: packages/dougabako-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dougabako.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dougabako.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dougabako.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://dougabako.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dougabako
- group: auth
  href: https://artifacts.apis.io/dougabako-com/security/dougabako-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dougabako-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dougabako.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://dougabako.com/en/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://dougabako.com/openapi.json
created: '2026-12-25'
description: Dougabako provides free, browser‑based video editing assistance tools for creators. Its suite checks captions, thumbnails, YouTube chapters and delivery files without requiring sign‑in or uploads. Six basic checks are available instantly, with optional paid exports. The service targets editors and creators in Japan and globally, offering a simple UI and open API for integration.
image: https://dougabako.com/en/og/home.png
json_schemas:
- name: PostApiV1InspectRequest
  property_count: 5
  slug: dougabako-com-post-api-v1-inspect-request
- name: PostApiV1InspectResponse
  property_count: 5
  slug: dougabako-com-post-api-v1-inspect-response
- name: PostApiV1RetimeRequest
  property_count: 3
  slug: dougabako-com-post-api-v1-retime-request
- name: PostApiV1RetimeResponse
  property_count: 2
  slug: dougabako-com-post-api-v1-retime-response
jsonld:
- class_count: 4
  name: Dougabako Com Context
  property_count: 13
  slug: dougabako-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at dougabako.com requiring an API key.
  name: Dougabako MCP Server
  slug: dougabako-com-mcp-yml
modified: '2026-12-25'
name: Dougabako
nav: Providers
network: true
overview: 'Dougabako publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Openapi API, and 1 more. Tagged areas include Video Tools, Free, Japan, and Creators.


  The Dougabako catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dougabako''s developer surface includes engineering blog, documentation, API reference, and 18 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Dougabako API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: dougabako-com-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Dougabako Domain Security
  slug: dougabako-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: inspect-video
  slug: dougabako-com-inspect-video
  url: https://artifacts.apis.io/dougabako-com/skills/dougabako-com-inspect-video.md
slug: dougabako-com
tags:
- Video Tools
- Free
- Japan
- Creators
website: https://dougabako.com/en/
---
