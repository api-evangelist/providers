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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public Adjusters Directory API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Public Adjusters Directory API
  slug: publicadjusters-fyi-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/publicadjusters-fyi/rules/publicadjusters-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/publicadjusters-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/publicadjusters-fyi/json-ld/publicadjusters-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/publicadjusters-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/publicadjusters-fyi/vocabulary/publicadjusters-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/publicadjusters-fyi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/publicadjusters-fyi/data-model/publicadjusters-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publicadjusters-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/publicadjusters-fyi/security/publicadjusters-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/publicadjusters-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/publicadjusters-fyi/conformance/publicadjusters-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publicadjusters-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publicadjusters-fyi/llms/publicadjusters-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publicadjusters-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/publicadjusters-fyi/a2a/publicadjusters-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/publicadjusters-fyi-a2a.yml
- group: build
  href: https://artifacts.apis.io/publicadjusters-fyi/mcp/publicadjusters-fyi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/publicadjusters-fyi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/publicadjusters-fyi/mcp/publicadjusters-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/publicadjusters-fyi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/publicadjusters-fyi/well-known/publicadjusters-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publicadjusters-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/publicadjusters-fyi/well-known/publicadjusters-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publicadjusters-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/publicadjusters-fyi/hosts/publicadjusters-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publicadjusters-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/publicadjusters-fyi/vendors/publicadjusters-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publicadjusters-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publicadjusters.fyi/terms
- group: operate
  title: ''
  type: Support
  url: https://publicadjusters.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publicadjusters.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://publicadjusters.fyi/news
- group: docs
  title: ''
  type: Documentation
  url: https://publicadjusters.fyi/guides
- group: docs
  title: ''
  type: APIReference
  url: https://publicadjusters.fyi/developers
- group: auth
  href: https://artifacts.apis.io/publicadjusters-fyi/security/publicadjusters-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/publicadjusters-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/publicadjusters-fyi/security/publicadjusters-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publicadjusters-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publicadjusters.fyi/
created: '2026-11-22'
description: Public Adjusters Directory is an online platform that aggregates licensed public adjusters across the United States and other countries. It provides searchable listings, detailed profiles, licensing information, and tools such as fee calculators and claim deadline reminders. The site also offers guides, product recommendations, and a marketplace for related services, helping policyholders find qualified professionals to manage property insurance claims.
image: https://publicadjusters.fyi/og
json_schemas:
- name: PostApiV1CategoriesRequest
  property_count: 3
  slug: publicadjusters-fyi-post-api-v1-categories-request
jsonld:
- class_count: 1
  name: Publicadjusters Fyi Context
  property_count: 3
  slug: publicadjusters-fyi-context
layout: provider
mcp_servers:
- description: Remote MCP server at publicadjusters.fyi.
  name: Public Adjusters Directory MCP Server
  slug: publicadjusters-fyi-mcp-yml
modified: '2026-11-22'
name: Public Adjusters Directory
nav: Providers
network: true
overview: 'Public Adjusters Directory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public Adjusters, Insurance, Claims, Directory, and Marketplace.


  The Public Adjusters Directory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Public Adjusters Directory''s developer surface includes support, documentation, API reference, and 20 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Public Adjusters Directory API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: publicadjusters-fyi-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 16.6
      score: 24.8
      weight: 0.15
    base: 23.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 20.9
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Public Adjusters Directory Domain Security
  slug: publicadjusters-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Public Adjusters Directory Vulnerability Disclosure
  slug: publicadjusters-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: publicadjusters-fyi
tags:
- Public Adjusters
- Insurance
- Claims
- Directory
- Marketplace
website: https://publicadjusters.fyi/
---
