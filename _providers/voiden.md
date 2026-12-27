---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public API for Voiden platform, documented in markdown pages.
  name: Voiden API
  slug: api
- description: 'Voiden is a desktop application (Electron/TypeScript) for API design, testing, and documentation using .void file format — plain Markdown with structured request blocks. Features reusable blocks with '
  name: Voiden Desktop Tool
  slug: voiden-tool
- baseURL: https://echo.voiden.md
  baseurl_source: declared
  description: Voiden API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Voiden API
  slug: voiden-api
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/voiden/authentication/voiden-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voiden-authentication.yml
- group: other
  href: https://artifacts.apis.io/voiden/vendors/voiden-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voiden-vendors.yml
- group: design
  href: https://artifacts.apis.io/voiden/rules/voiden-rules.yml
  title: ''
  type: Spectral
  url: rules/voiden-rules.yml
- group: design
  href: https://artifacts.apis.io/voiden/rules/voiden-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/voiden-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/voiden/data-model/voiden-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voiden-data-model.yml
- group: build
  href: https://artifacts.apis.io/voiden/cli/voiden-cli.yml
  title: ''
  type: CLI
  url: cli/voiden-cli.yml
- group: design
  href: https://artifacts.apis.io/voiden/conformance/voiden-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voiden-conformance.yml
- group: other
  href: https://artifacts.apis.io/voiden/hosts/voiden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voiden-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://voiden.md/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voiden.md/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voiden.md/docs/getting-started-section/intro
- group: commercial
  href: https://artifacts.apis.io/voiden/plans/voiden-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voiden-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voiden/rate-limits/voiden-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voiden-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voiden/finops/voiden-finops.yml
  title: ''
  type: FinOps
  url: finops/voiden-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/VoidenHQ/voiden/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/VoidenHQ/voiden/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/VoidenHQ/voiden/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/VoidenHQ/voiden/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/VoidenHQ/voiden/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/voiden/security/voiden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voiden-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/voiden
- group: company
  title: ''
  type: Website
  url: https://voiden.md/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/VoidenHQ/voiden
- group: docs
  href: https://artifacts.apis.io/voiden/json-schema/voiden-void-file-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/voiden-void-file-schema.json
- group: design
  href: https://artifacts.apis.io/voiden/json-structure/voiden-void-file-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/voiden-void-file-structure.json
- group: design
  href: https://artifacts.apis.io/voiden/json-ld/voiden-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voiden-context.jsonld
- group: design
  href: https://artifacts.apis.io/voiden/vocabulary/voiden-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voiden-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://voiden.md/blog/
- group: commercial
  title: ''
  type: License
  url: https://github.com/VoidenHQ/voiden/blob/main/LICENSE
- group: commercial
  href: https://artifacts.apis.io/voiden/terms/voiden-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voiden-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/voiden/data-license/voiden-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voiden-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/voidenhq/voiden
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.voiden.md/
coverage:
  checked: '2026-12-12'
  detail: Provider documentation is markdown only and no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.voiden.md/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-01-02'
description: Voiden.md is an offline‑first, Git‑native API workspace that lets developers design, test, document, and mock APIs using plain Markdown “.void” files stored alongside code. The platform offers composable, reusable blocks for endpoints, authentication, headers, parameters, and request bodies that can be inherited and versioned, eliminating copy‑paste drift. It supports REST, GraphQL, WebSocket, and gRPC, and runs as a cross‑platform Electron application built with TypeScript. Voiden is open‑source under the Apache 2.0 license and aims to bring a developer‑first, offline‑first experience to API development.
finops:
- has_sources: false
  method: generated
  name: Voiden Finops
  primary_unit: request
  service_category: API
  slug: voiden-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voiden.png
json_schemas:
- name: PostUsersRequest
  property_count: 2
  slug: voiden-post-users-request
- name: Voiden .void File
  property_count: 5
  slug: voiden-void-file
json_structures:
- name: Voiden Void File Structure
  property_count: 0
  slug: voiden-void-file-structure
jsonld:
- class_count: 14
  name: Voiden Context
  property_count: 0
  slug: voiden-context
layout: provider
modified: '2026-05-03'
name: Voiden
nav: Providers
network: true
overview: 'Voiden is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Design, API Testing, API Documentation, Developer Tools, and Git-Native.


  The Voiden catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Voiden''s developer surface includes authentication, CLI, support, getting-started guide, engineering blog, and 28 more developer resources.'
plans:
- name: Voiden Plans Pricing
  plan_count: 3
  slug: voiden-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Voiden Rate Limits
  slug: voiden-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Voiden — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: voiden-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Voiden API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: voiden-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    - against: base
      contribution: 6.23
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 29
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 23.4
    developer_ergonomics: 64.4
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.6
  provenance:
    conformance: derived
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
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voiden/voiden-2026-06-20T201127.png
security:
- kind: authentication
  name: Voiden Authentication
  slug: voiden-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Voiden Domain Security
  slug: voiden-domain-security
  summary_line: TLSv1.3
slug: voiden
tags:
- API Design
- API Testing
- API Documentation
- Developer Tools
- Git-Native
- Markdown
website: https://voiden.md/
---
