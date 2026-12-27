---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides raw endpoints and MCP server for accessing markdown skills and agent memory. Documentation is at https://emdly.com/docs.
  name: emdly API
  slug: emdly-api
- description: 'emdly API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: emdly API
  slug: emdly-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/emdly-com/rules/emdly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/emdly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/emdly-com/json-ld/emdly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emdly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/emdly-com/vocabulary/emdly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emdly-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emdly-com/data-model/emdly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emdly-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/emdly-com/authentication/emdly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emdly-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/emdly-com/conformance/emdly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emdly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emdly-com/llms/emdly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emdly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emdly-com/mcp/emdly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emdly-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emdly-com/well-known/emdly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emdly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/emdly-com/hosts/emdly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emdly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emdly-com/vendors/emdly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emdly-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emdlycom
- group: auth
  href: https://artifacts.apis.io/emdly-com/security/emdly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emdly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emdly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://emdly.com/docs
- group: company
  title: ''
  type: Blog
  url: https://emdly.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emdly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emdly.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://emdly.com/status
coverage:
  checked: '2026-11-06'
  detail: Documentation pages are served as Markdown but no machine‑readable OpenAPI/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://emdly.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: emdly provides Markdown skills and memory for AI agents, offering a catalog of 78 skills that can be upvoted and installed into Claude with a single command. It includes a developer portal, API status page, CLI on npm, and open-source skill stack on GitHub, targeting AI developers seeking modular markdown capabilities.
image: https://emdly.com/og/catalog.png
json_schemas:
- name: GetRawOwnerSkillMdResponse
  property_count: 3
  slug: emdly-com-get-raw-owner-skill-md-response
- name: GetRawOwnerSkillSkillMdResponse
  property_count: 3
  slug: emdly-com-get-raw-owner-skill-skill-md-response
- name: PostV1SkillsRequest
  property_count: 3
  slug: emdly-com-post-v1-skills-request
- name: PutV1SkillsOwnerSkillRequest
  property_count: 2
  slug: emdly-com-put-v1-skills-owner-skill-request
jsonld:
- class_count: 4
  name: Emdly Com Context
  property_count: 7
  slug: emdly-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at emdly.com.
  name: emdly MCP Server
  slug: emdly-com-mcp-yml
modified: '2026-11-06'
name: emdly
nav: Providers
network: true
overview: 'emdly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Markdown skills, and Open Source.


  The emdly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  emdly''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: emdly API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: emdly-com-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: emdly Authentication
  slug: emdly-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: emdly Domain Security
  slug: emdly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emdly-com
tags:
- AI Agents
- Markdown skills
- Open Source
website: https://emdly.com/
---
