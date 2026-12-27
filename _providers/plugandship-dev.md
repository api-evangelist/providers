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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public MCP API providing access to registered MCP servers, agent skills, and plugins.
  name: Plug and Ship MCP API
  slug: plug-and-ship-mcp-api
- description: 'Plug and Ship API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Plug and Ship API
  slug: plugandship-dev-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/plugandship-dev/rules/plugandship-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/plugandship-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/plugandship-dev/json-ld/plugandship-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plugandship-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/plugandship-dev/vocabulary/plugandship-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plugandship-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plugandship-dev/data-model/plugandship-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plugandship-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/plugandship-dev/conformance/plugandship-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plugandship-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plugandship-dev/llms/plugandship-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plugandship-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/plugandship-dev/hosts/plugandship-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plugandship-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/plugandship-dev/vendors/plugandship-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plugandship-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plugandship-dev/security/plugandship-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plugandship-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plugandship.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plugandship.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://plugandship.dev/category/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plugandship/plugandship-mcp
- group: company
  title: ''
  type: Newsroom
  url: https://plugandship.dev/category/media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plugandship.dev/privacy
- group: auth
  title: ''
  type: Security
  url: https://plugandship.dev/category/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plugandship.dev/terms
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP JSON‑RPC endpoint is listed.
  evidence:
  - status: 405
    url: https://plugandship.dev/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Plug and Ship provides a public directory of Model Context Protocol (MCP) servers, agent skills, and plugins for AI coding agents. The platform indexes thousands of tools, offers a searchable launch board, and hosts documentation for developers to submit and discover MCP resources. It operates a developer portal, API reference, and community pages, supporting open integration and data sharing.
image: https://plugandship.dev/opengraph-image?4ec92c2fa32150c2
json_schemas:
- name: PostScrapeRequest
  property_count: 1
  slug: plugandship-dev-post-scrape-request
jsonld:
- class_count: 1
  name: Plugandship Dev Context
  property_count: 1
  slug: plugandship-dev-context
layout: provider
modified: '2026-11-21'
name: Plug and Ship
nav: Providers
network: true
overview: 'Plug and Ship is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Directory, Open Source, and Tools.


  The Plug and Ship catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plug and Ship''s developer surface includes documentation and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Plug and Ship API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: plugandship-dev-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plug and Ship Domain Security
  slug: plugandship-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plugandship-dev
tags:
- Company
- Artificial Intelligence
- Directory
- Open Source
- Tools
website: https://plugandship.dev/
---
