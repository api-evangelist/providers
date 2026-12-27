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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: mdprint Agentic Access
  operation_count: 5
  slug: mdprint-app-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://mdprint.app
  baseurl_source: declared
  description: The Ask API from mdprint — 1 operation(s) for ask.
  name: mdprint Ask API
  slug: mdprint-app-ask-api
- baseURL: https://mdprint.app
  baseurl_source: declared
  description: The Docs API from mdprint — 1 operation(s) for docs.
  name: mdprint Docs API
  slug: mdprint-app-docs-api
- baseURL: https://mdprint.app
  baseurl_source: declared
  description: The Examples API from mdprint — 1 operation(s) for examples.
  name: mdprint Examples API
  slug: mdprint-app-examples-api
- baseURL: https://mdprint.app
  baseurl_source: declared
  description: The Info API from mdprint — 1 operation(s) for info.
  name: mdprint Info API
  slug: mdprint-app-info-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/mdprint-app/capabilities/mdprint-app-capability-edges.yml
  title: mdprint Business Capability Map
  type: CapabilityMap
  url: capabilities/mdprint-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mdprint-app/agentic-access/mdprint-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mdprint-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mdprint-app/rules/mdprint-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mdprint-app-rules.yml
- group: design
  href: https://artifacts.apis.io/mdprint-app/json-ld/mdprint-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mdprint-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/mdprint-app/vocabulary/mdprint-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mdprint-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mdprint-app/data-model/mdprint-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mdprint-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/mdprint-app/cli/mdprint-app-cli.yml
  title: ''
  type: CLI
  url: cli/mdprint-app-cli.yml
- group: design
  href: https://artifacts.apis.io/mdprint-app/conventions/mdprint-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mdprint-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/mdprint-app/errors/mdprint-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mdprint-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mdprint-app/conformance/mdprint-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mdprint-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mdprint-app/llms/mdprint-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mdprint-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/mdprint-app/well-known/mdprint-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mdprint-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mdprint-app/hosts/mdprint-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mdprint-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mdprint-app/vendors/mdprint-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mdprint-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mdprint.app/pricing.md
- group: auth
  href: https://artifacts.apis.io/mdprint-app/security/mdprint-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdprint-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdprint.app/
- group: docs
  title: ''
  type: Documentation
  url: https://mdprint.app/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdprint.app/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://mdprint.app/contact/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mdprint.app/developers/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mdprint.app/.well-known/agent-skills/index.json
created: '2026-11-18'
description: mdprint is a free, privacy‑first tool for converting Markdown to PDF, built by the Belgian web studio Fokuus. It runs entirely in the browser with no uploads, no accounts, and no tracking, supporting 18 languages and offering features like live preview, tables, math, diagrams, and export options. The service is hosted on Netlify and aims to provide a secure, offline‑capable conversion experience for users worldwide.
image: https://mdprint.app/og-default.png
json_schemas:
- name: Doc
  property_count: 5
  slug: mdprint-app-doc
- name: DocSummary
  property_count: 3
  slug: mdprint-app-doc-summary
- name: Example
  property_count: 4
  slug: mdprint-app-example
- name: ProductInfo
  property_count: 5
  slug: mdprint-app-product-info
- name: SearchQuery
  property_count: 3
  slug: mdprint-app-search-query
- name: SearchResponse
  property_count: 0
  slug: mdprint-app-search-response
jsonld:
- class_count: 9
  name: Mdprint App Context
  property_count: 21
  slug: mdprint-app-context
layout: provider
modified: '2026-11-18'
name: mdprint
nav: Providers
network: true
overview: 'mdprint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ask API, Docs API, Examples API, and 1 more. Tagged areas include Tool, Markdown, PDF, Privacy, and Open Source.


  The mdprint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mdprint''s developer surface includes CLI, pricing, documentation, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: mdprint API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 5
  slug: mdprint-app-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 38.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 34.2
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mdprint-app/mdprint-app-2026-12-08T230511.png
security:
- kind: domain-security
  name: mdprint Domain Security
  slug: mdprint-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mdprint-app
tags:
- Tool
- Markdown
- PDF
- Privacy
- Open Source
website: https://mdprint.app/
---
