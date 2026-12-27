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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Conductor API provides access to its platform services as documented in the reference guide.
  name: Conductor API
  slug: conductor-api
- baseURL: https://api.conductor.build
  baseurl_source: declared
  description: Conductor API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Conductor API
  slug: conductor-build-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/conductor-build/rules/conductor-build-rules.yml
  title: ''
  type: Spectral
  url: rules/conductor-build-rules.yml
- group: design
  href: https://artifacts.apis.io/conductor-build/json-ld/conductor-build-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conductor-build-context.jsonld
- group: design
  href: https://artifacts.apis.io/conductor-build/vocabulary/conductor-build-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conductor-build-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/conductor-build/data-model/conductor-build-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conductor-build-data-model.yml
- group: operate
  href: https://artifacts.apis.io/conductor-build/changelog/conductor-build-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conductor-build-changelog.yml
- group: auth
  href: https://artifacts.apis.io/conductor-build/security/conductor-build-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/conductor-build-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/conductor-build/conformance/conductor-build-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conductor-build-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conductor-build/llms/conductor-build-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conductor-build-llms.txt
- group: auth
  href: https://artifacts.apis.io/conductor-build/well-known/conductor-build-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conductor-build-security.txt
- group: auth
  href: https://artifacts.apis.io/conductor-build/well-known/conductor-build-conductor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conductor-build-conductor-security.txt
- group: agent
  href: https://artifacts.apis.io/conductor-build/well-known/conductor-build-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conductor-build-well-known.yml
- group: other
  href: https://artifacts.apis.io/conductor-build/hosts/conductor-build-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conductor-build-hosts.yml
- group: other
  href: https://artifacts.apis.io/conductor-build/vendors/conductor-build-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conductor-build-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conductor.build/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conductor.build/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.conductor.build/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.conductor.build/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.conductor.build/docs/cloud/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conductor.build/
- group: docs
  title: ''
  type: APIReference
  url: https://www.conductor.build/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/conductor-build/security/conductor-build-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conductor-build-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conductor-build/security/conductor-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conductor-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conductor.build
coverage:
  checked: '2026-12-14'
  detail: OpenAPI spec at https://api.conductor.build/v0/openapi.json describes a different product, so no owned contract was found.
  evidence:
  - status: 200
    url: https://api.conductor.build/v0/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Conductor provides a cloud platform that lets developers run teams of coding agents in isolated microVM sandboxes. Users can create workspaces, share them with teammates, and interact with agents via desktop, mobile, or API integrations. The service supports first‑party agents such as Claude Code, Codex, Cursor, OpenCode, Muse Code, and Antigravity.
image: https://www.conductor.build/opengraph-image?e6005c6902b946ec
json_schemas:
- name: PostV0RoutinesRequest
  property_count: 5
  slug: conductor-build-post-v0-routines-request
- name: PostV0WorkspacesIdRenameRequest
  property_count: 1
  slug: conductor-build-post-v0-workspaces-id-rename-request
- name: PostV0WorkspacesRequest
  property_count: 4
  slug: conductor-build-post-v0-workspaces-request
jsonld:
- class_count: 3
  name: Conductor Build Context
  property_count: 5
  slug: conductor-build-context
layout: provider
modified: '2026-12-14'
name: Conductor
nav: Providers
network: true
overview: 'Conductor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cloud, Collaboration, and Development.


  The Conductor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conductor''s developer surface includes changelog, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Conductor API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: conductor-build-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 31.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.72
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 32.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Conductor Domain Security
  slug: conductor-build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Conductor Vulnerability Disclosure
  slug: conductor-build-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: conductor-build
tags:
- Company
- Artificial Intelligence
- Cloud
- Collaboration
- Development
- Automation
website: https://conductor.build
---
