---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: three_quarters
    consent_identity: signal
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
    operation_distinctiveness: na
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
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Connect an AI agent to Loglune – MCP server and CLI documentation
  name: Loglune API
  slug: loglune-api
- description: 'Loglune API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Loglune API
  slug: loglune-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/loglune-com/capabilities/loglune-com-capability-edges.yml
  title: Loglune Business Capability Map
  type: CapabilityMap
  url: capabilities/loglune-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/loglune-com/plans/loglune-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loglune-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loglune-com/rules/loglune-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loglune-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loglune-com/json-ld/loglune-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loglune-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/loglune-com/vocabulary/loglune-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loglune-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loglune-com/data-model/loglune-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loglune-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/loglune-com/cli/loglune-com-cli.yml
  title: ''
  type: CLI
  url: cli/loglune-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/loglune-com/security/loglune-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/loglune-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/loglune-com/conformance/loglune-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loglune-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/loglune-com/well-known/loglune-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loglune-com-security.txt
- group: agent
  href: https://artifacts.apis.io/loglune-com/well-known/loglune-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loglune-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loglune-com/hosts/loglune-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loglune-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loglune-com/vendors/loglune-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loglune-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/loglune-com/packages/loglune-com-packages.yml
  title: ''
  type: Packages
  url: packages/loglune-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@loglune/sdk
- group: auth
  href: https://artifacts.apis.io/loglune-com/security/loglune-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loglune-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loglune-com/security/loglune-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loglune-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loglune.com/
- group: docs
  title: ''
  type: Documentation
  url: https://loglune.com/docs/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://loglune.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://loglune.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loglune.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loglune.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://loglune.com/api/mcp
  - status: 200
    url: https://loglune.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Loglune is a B2B feature‑flag platform that records every flag change and can reproduce the exact flag evaluation from any past moment. Teams use it to debug bugs, test releases, and ensure consistency across environments without touching production. The service offers free and paid plans, SDKs for Node.js, and a web console for managing flags and reproductions.
image: https://loglune.com/opengraph-image.png?v=20260829
json_schemas:
- name: PostApiFlagsRequest
  property_count: 6
  slug: loglune-com-post-api-flags-request
- name: PostApiFlagsResponse
  property_count: 4
  slug: loglune-com-post-api-flags-response
jsonld:
- class_count: 2
  name: Loglune Com Context
  property_count: 10
  slug: loglune-com-context
layout: provider
modified: '2026-11-17'
name: Loglune
nav: Providers
network: true
overview: 'Loglune is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feature-Flag, B2B, Software-as-a-Service, and DevOps.


  The Loglune catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loglune''s developer surface includes CLI, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Loglune Plans Pricing
  plan_count: 6
  slug: loglune-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Loglune API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: loglune-com-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 32.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.28
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loglune-com/loglune-com-2026-12-08T225212.png
security:
- kind: domain-security
  name: Loglune Domain Security
  slug: loglune-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Loglune Vulnerability Disclosure
  slug: loglune-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loglune-com
tags:
- Company
- Feature-Flag
- B2B
- Software-as-a-Service
- DevOps
website: https://loglune.com/
---
