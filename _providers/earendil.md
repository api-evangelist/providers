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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Documentation site for Earendil products including Pi, Radius, and Gondolin, providing guides, quickstarts, SDK references, and MCP information.
  name: Earendil Docs API
  slug: earendil-docs-api
- description: Earendil API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Earendil API
  slug: earendil-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/earendil/rules/earendil-rules.yml
  title: ''
  type: Spectral
  url: rules/earendil-rules.yml
- group: design
  href: https://artifacts.apis.io/earendil/json-ld/earendil-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/earendil-context.jsonld
- group: design
  href: https://artifacts.apis.io/earendil/vocabulary/earendil-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/earendil-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/earendil/data-model/earendil-data-model.yml
  title: ''
  type: DataModel
  url: data-model/earendil-data-model.yml
- group: build
  href: https://artifacts.apis.io/earendil/cli/earendil-cli.yml
  title: ''
  type: CLI
  url: cli/earendil-cli.yml
- group: auth
  href: https://artifacts.apis.io/earendil/authentication/earendil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/earendil-authentication.yml
- group: design
  href: https://artifacts.apis.io/earendil/conformance/earendil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/earendil-conformance.yml
- group: agent
  href: https://artifacts.apis.io/earendil/llms/earendil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earendil-llms.txt
- group: agent
  href: https://artifacts.apis.io/earendil/well-known/earendil-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earendil-well-known.yml
- group: other
  href: https://artifacts.apis.io/earendil/hosts/earendil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/earendil-hosts.yml
- group: other
  href: https://artifacts.apis.io/earendil/vendors/earendil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/earendil-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.earendil.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/earendil-works
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.earendil.com/pi/latest/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.earendil.com/
- group: auth
  href: https://artifacts.apis.io/earendil/security/earendil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earendil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.earendil.com
coverage:
  checked: '2026-12-15'
  detail: Documentation is available at https://docs.earendil.com/ but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be found.
  evidence:
  - status: 200
    url: https://docs.earendil.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Earendil Inc. crafts tools to harness AI with Pi, Radius, and Lefos. Built in the open, shaped by the people who use them. The company focuses on AI-driven solutions, offering platforms for developers and enterprises. It provides open-source libraries, cloud services, and community resources to accelerate AI integration across industries.
image: https://earendil.com/static/favicon/android-chrome-512x512.png
json_schemas:
- name: PostSummarizeResponse
  property_count: 1
  slug: earendil-post-summarize-response
- name: PostV1DecisionsRequest
  property_count: 2
  slug: earendil-post-v1-decisions-request
- name: PostV1DecisionsResponse
  property_count: 3
  slug: earendil-post-v1-decisions-response
jsonld:
- class_count: 3
  name: Earendil Context
  property_count: 6
  slug: earendil-context
layout: provider
modified: '2026-12-15'
name: Earendil
nav: Providers
network: true
overview: 'Earendil is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Open Source, Cloud, and Developer Tools.


  The Earendil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Earendil''s developer surface includes CLI, authentication, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Earendil API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: earendil-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 25.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 21.7
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 24.7
  provenance:
    conformance: derived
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
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Earendil Authentication
  slug: earendil-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Earendil Domain Security
  slug: earendil-domain-security
  summary_line: TLSv1.3 · DMARC
slug: earendil
tags:
- Company
- Artificial Intelligence
- Open Source
- Cloud
- Developer Tools
website: https://www.earendil.com
---
