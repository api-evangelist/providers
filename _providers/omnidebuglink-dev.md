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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides remote debugging capabilities across multiple platforms via MCP calls. Documentation is at the capabilities page.
  name: OmniDebugLink API
  slug: omnidebuglink-api
- description: 'OmniDebugLink API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OmniDebugLink API
  slug: omnidebuglink-dev-api
artifact_total: 6
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.omnidebuglink.dev/platforms/flutter/
- group: design
  href: https://artifacts.apis.io/omnidebuglink-dev/rules/omnidebuglink-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/omnidebuglink-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/omnidebuglink-dev/json-ld/omnidebuglink-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omnidebuglink-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/omnidebuglink-dev/vocabulary/omnidebuglink-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omnidebuglink-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/omnidebuglink-dev/data-model/omnidebuglink-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omnidebuglink-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/omnidebuglink-dev/changelog/omnidebuglink-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omnidebuglink-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/omnidebuglink-dev/conformance/omnidebuglink-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omnidebuglink-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omnidebuglink-dev/well-known/omnidebuglink-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omnidebuglink-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/omnidebuglink-dev/hosts/omnidebuglink-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnidebuglink-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/omnidebuglink-dev/vendors/omnidebuglink-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omnidebuglink-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omnidebuglink.dev/terms.html
- group: build
  title: ''
  type: SDKs
  url: https://www.omnidebuglink.dev/capabilities/sdks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omnidebuglink.dev/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omnidebuglink
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.omnidebuglink.dev/changelog/
- group: auth
  href: https://artifacts.apis.io/omnidebuglink-dev/security/omnidebuglink-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnidebuglink-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omnidebuglink.dev/
created: '2026-11-19'
description: OmniDebugLink provides AI‑driven real‑device debugging and test automation across seven platforms (Unity, Android, iOS, Flutter, React Native, Godot, Web). It relays MCP calls from AI tools to apps on real devices, offering UI tree introspection, screenshots, input injection, log capture and synchronous end‑to‑end test flows. Free during public beta, it aims to simplify remote debugging without LAN or USB constraints.
image: https://www.omnidebuglink.dev/og.png
json_schemas:
- name: PostRegisterRequest
  property_count: 2
  slug: omnidebuglink-dev-post-register-request
jsonld:
- class_count: 1
  name: Omnidebuglink Dev Context
  property_count: 2
  slug: omnidebuglink-dev-context
layout: provider
modified: '2026-11-19'
name: OmniDebugLink
nav: Providers
network: true
overview: 'OmniDebugLink is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Debugging, Real-Device, Automation, and SDK.


  The OmniDebugLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OmniDebugLink''s developer surface includes getting-started guide, changelog, and 15 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: OmniDebugLink API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: omnidebuglink-dev-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OmniDebugLink Domain Security
  slug: omnidebuglink-dev-domain-security
  summary_line: TLSv1.3
slug: omnidebuglink-dev
tags:
- Artificial Intelligence
- Debugging
- Real-Device
- Automation
- SDK
website: https://omnidebuglink.dev/
---
