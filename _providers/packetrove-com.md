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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Packetrove Agentic Access
  operation_count: 7
  slug: packetrove-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.packetrove.com
  baseurl_source: declared
  description: Diagnostics for supplied public certificate bundles.
  name: Packetrove Certificates API
  slug: packetrove-com-certificates-api
- baseURL: https://api.packetrove.com
  baseurl_source: declared
  description: IP address and CIDR calculations.
  name: Packetrove CIDR API
  slug: packetrove-com-cidr-api
- baseURL: https://api.packetrove.com
  baseurl_source: declared
  description: Request-based IP address diagnostics.
  name: Packetrove IP API
  slug: packetrove-com-ip-api
- baseURL: https://api.packetrove.com
  baseurl_source: declared
  description: Service metadata.
  name: Packetrove Platform API
  slug: packetrove-com-platform-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/packetrove-com/agentic-access/packetrove-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/packetrove-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/packetrove-com/rules/packetrove-com-rules.yml
  title: ''
  type: Spectral
  url: rules/packetrove-com-rules.yml
- group: design
  href: https://artifacts.apis.io/packetrove-com/json-ld/packetrove-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/packetrove-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/packetrove-com/vocabulary/packetrove-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/packetrove-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/packetrove-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/packetrove-com/data-model/packetrove-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/packetrove-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/packetrove-com/errors/packetrove-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/packetrove-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/packetrove-com/conformance/packetrove-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packetrove-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/packetrove-com/mcp/packetrove-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/packetrove-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/packetrove-com/hosts/packetrove-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/packetrove-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/packetrove-com/vendors/packetrove-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/packetrove-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packetrove.com/terms
- group: operate
  title: ''
  type: Support
  url: https://packetrove.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packetrove.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.packetrove.com/
- group: docs
  title: ''
  type: APIReference
  url: https://packetrove.com/docs/api
- group: auth
  href: https://artifacts.apis.io/packetrove-com/security/packetrove-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packetrove-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packetrove.com/
created: '2026-11-20'
description: Packetrove provides open source network tools for developers and AI agents, accessible via web, API, CLI, and MCP. It offers utilities for network diagnostics, monitoring, and automation without requiring an account. The platform emphasizes human-friendly interfaces and agent integration, aiming to simplify network operations and empower developers with programmable tools.
image: https://packetrove.com/packetrove-social-preview-1280x640.png
json_schemas:
- name: CertificateBundleRequest
  property_count: 3
  slug: packetrove-com-certificate-bundle-request
- name: CertificateBundleResult
  property_count: 7
  slug: packetrove-com-certificate-bundle-result
- name: CidrCoverResult
  property_count: 7
  slug: packetrove-com-cidr-cover-result
- name: CidrSubtractRequest
  property_count: 2
  slug: packetrove-com-cidr-subtract-request
- name: CidrSubtractResult
  property_count: 7
  slug: packetrove-com-cidr-subtract-result
- name: RangeToCidrsResult
  property_count: 5
  slug: packetrove-com-range-to-cidrs-result
jsonld:
- class_count: 10
  name: Packetrove Com Context
  property_count: 31
  slug: packetrove-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.packetrove.com.
  name: Packetrove MCP Server
  slug: packetrove-com-mcp-yml
modified: '2026-11-20'
name: Packetrove
nav: Providers
network: true
overview: 'Packetrove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Certificates API, CIDR API, IP API, and 1 more. Tagged areas include Networks, Tools, Open Source, and Developers.


  The Packetrove catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Packetrove''s developer surface includes support, documentation, API reference, and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Packetrove API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: packetrove-com-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 22.7
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Packetrove Domain Security
  slug: packetrove-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: packetrove-com-cidr-workflow
  slug: packetrove-com-cidr-workflow
  url: https://artifacts.apis.io/packetrove-com/skills/packetrove-com-cidr-workflow.md
slug: packetrove-com
tags:
- Networks
- Tools
- Open Source
- Developers
website: https://packetrove.com/
---
