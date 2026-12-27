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
    operation_distinctiveness: false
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
  score: 31.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Orvio design catalog, documented at the developer portal.
  name: Orvio API
  slug: orvio-api
- description: 'Orvio API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Orvio API
  slug: orvio-design-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/orvio-design/rules/orvio-design-rules.yml
  title: ''
  type: Spectral
  url: rules/orvio-design-rules.yml
- group: design
  href: https://artifacts.apis.io/orvio-design/json-ld/orvio-design-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orvio-design-context.jsonld
- group: design
  href: https://artifacts.apis.io/orvio-design/vocabulary/orvio-design-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orvio-design-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orvio-design/data-model/orvio-design-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orvio-design-data-model.yml
- group: build
  href: https://artifacts.apis.io/orvio-design/cli/orvio-design-cli.yml
  title: ''
  type: CLI
  url: cli/orvio-design-cli.yml
- group: operate
  href: https://artifacts.apis.io/orvio-design/changelog/orvio-design-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orvio-design-changelog.yml
- group: design
  href: https://artifacts.apis.io/orvio-design/conventions/orvio-design-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orvio-design-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orvio-design/security/orvio-design-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orvio-design-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orvio-design/authentication/orvio-design-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orvio-design-authentication.yml
- group: design
  href: https://artifacts.apis.io/orvio-design/conformance/orvio-design-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orvio-design-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orvio-design/llms/orvio-design-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orvio-design-llms.txt
- group: auth
  href: https://artifacts.apis.io/orvio-design/well-known/orvio-design-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orvio-design-security.txt
- group: auth
  href: https://artifacts.apis.io/orvio-design/well-known/orvio-design-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orvio-design-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/orvio-design/well-known/orvio-design-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orvio-design-well-known.yml
- group: other
  href: https://artifacts.apis.io/orvio-design/hosts/orvio-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orvio-design-hosts.yml
- group: other
  href: https://artifacts.apis.io/orvio-design/vendors/orvio-design-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orvio-design-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://orvio.design/support
- group: start
  title: ''
  type: Login
  url: https://orvio.design/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://orvio.design/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://orvio.design/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://orvio.design/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/orvio-design/security/orvio-design-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orvio-design-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orvio-design/security/orvio-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orvio-design-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orvio.design/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orvio.design/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orvio.design/privacy
coverage:
  checked: '2026-11-20'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://orvio.design/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Orvio provides a catalog of independent, coded design products for websites, web apps, and mobile apps. Each product is fully designed, built, and reviewed by a person before release, offering complete UI components, tokens, and source files that agents can integrate via its MCP or CLI. The platform enables designers and developers to quickly adopt ready‑made designs, customize them, and streamline development workflows.
image: https://orvio.design/og/orvio.png
json_schemas:
- name: PostCodexInstallShRequest
  property_count: 3
  slug: orvio-design-post-codex-install-sh-request
- name: PostV1ImagesGenerationsRequest
  property_count: 3
  slug: orvio-design-post-v1-images-generations-request
- name: PostV1ImagesGenerationsResponse
  property_count: 1
  slug: orvio-design-post-v1-images-generations-response
jsonld:
- class_count: 3
  name: Orvio Design Context
  property_count: 3
  slug: orvio-design-context
layout: provider
modified: '2026-11-20'
name: Orvio
nav: Providers
network: true
overview: 'Orvio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Design, UI, Catalog, and Web.


  The Orvio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orvio''s developer surface includes CLI, changelog, authentication, support, documentation, getting-started guide, and 20 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Orvio API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: orvio-design-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 32.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 35.2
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orvio Authentication
  slug: orvio-design-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Orvio Domain Security
  slug: orvio-design-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orvio Vulnerability Disclosure
  slug: orvio-design-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orvio-design
tags:
- Design
- UI
- Catalog
- Web
website: https://orvio.design/
---
