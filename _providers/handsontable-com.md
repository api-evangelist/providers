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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Handsontable API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Handsontable API
  slug: handsontable-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/handsontable-com/rules/handsontable-com-rules.yml
  title: ''
  type: Spectral
  url: rules/handsontable-com-rules.yml
- group: design
  href: https://artifacts.apis.io/handsontable-com/json-ld/handsontable-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/handsontable-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/handsontable-com/vocabulary/handsontable-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/handsontable-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/handsontable-com/data-model/handsontable-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/handsontable-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/handsontable-com/security/handsontable-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/handsontable-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/handsontable-com/conformance/handsontable-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handsontable-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/handsontable-com/llms/handsontable-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handsontable-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/handsontable-com/well-known/handsontable-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/handsontable-com-security.txt
- group: agent
  href: https://artifacts.apis.io/handsontable-com/well-known/handsontable-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handsontable-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/handsontable-com/hosts/handsontable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handsontable-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/handsontable-com/vendors/handsontable-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handsontable-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://handsontable.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handsontable.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/handsontable
- group: operate
  title: ''
  type: ChangeLog
  url: https://handsontable.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://handsontable.com/docs/hyperformula/guide/setup-coding-agent.html
- group: auth
  href: https://artifacts.apis.io/handsontable-com/security/handsontable-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/handsontable-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handsontable-com/security/handsontable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handsontable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handsontable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://handsontable.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://handsontable.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://handsontable.com/blog
- group: operate
  title: ''
  type: Support
  url: https://handsontable.com/support
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/handsontable/handsontable-skills
coverage:
  checked: '2026-11-11'
  detail: API reference pages are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://handsontable.com/docs/hyperformula/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Handsontable provides a JavaScript data grid component that looks and feels like a spreadsheet, offering integrations for React, Angular, Vue, and vanilla JS. It includes over 400 Excel‑compatible functions, a GPLv3 or commercial license, and a suite of tools such as HyperFormula, Theme Builder, and a headless engine. The platform targets developers building data‑intensive applications, offering extensive documentation, demos, and pricing options for enterprises and individuals.
image: https://handsontable.com/og/default.png
json_schemas:
- name: PostGraphqlRequest
  property_count: 1
  slug: handsontable-com-post-graphql-request
- name: PostGraphqlResponse
  property_count: 3
  slug: handsontable-com-post-graphql-response
jsonld:
- class_count: 2
  name: Handsontable Com Context
  property_count: 4
  slug: handsontable-com-context
layout: provider
modified: '2026-11-10'
name: Handsontable
nav: Providers
network: true
overview: 'Handsontable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include JavaScript data grid, Spreadsheet component, Hyper Formula, Developers, and Finance.


  The Handsontable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Handsontable''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, support, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Handsontable API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: handsontable-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 13.2
      score: 23.3
      weight: 0.15
    base: 31.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 32.6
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handsontable-com/handsontable-com-2026-12-08T213829.png
security:
- kind: domain-security
  name: Handsontable Domain Security
  slug: handsontable-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Handsontable Vulnerability Disclosure
  slug: handsontable-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: handsontable-com
tags:
- JavaScript data grid
- Spreadsheet component
- Hyper Formula
- Developers
- Finance
- Design Systems
- Salesforce
website: https://handsontable.com/
---
