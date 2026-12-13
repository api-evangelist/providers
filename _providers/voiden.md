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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: 'Voiden is a desktop application (Electron/TypeScript) for API design, testing, and documentation using .void file format — plain Markdown with structured request blocks. Features reusable blocks with '
  name: Voiden Desktop Tool
  slug: voiden-tool
artifact_total: 9
common:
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
  title: ''
  type: AgentSkills
  url: https://github.com/voidenhq/voiden
created: '2026-01-02'
description: Voiden is an offline-first, Git-native API workspace that unifies API design, testing, and documentation in plain Markdown .void files stored alongside your codebase. It uses composable, reusable blocks (endpoints, auth, headers, params, bodies) that behave like code — inheritable, versionable, and composable — eliminating copy-paste drift across API definitions. Supports REST, GraphQL, WebSocket, and gRPC. Built on Electron (TypeScript), Apache 2.0 licensed.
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
overview: 'Voiden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Design, API Testing, API Documentation, Developer Tools, and Git-Native.


  The Voiden catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voiden''s developer surface includes engineering blog and 20 more developer resources.'
plans:
- name: Voiden Plans Pricing
  plan_count: 3
  slug: voiden-plans-pricing
random_paper: 1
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
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: base
      contribution: 7.54
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 24.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 21.3
    developer_ergonomics: 17.9
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voiden/voiden-2026-06-20T201127.png
security:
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
