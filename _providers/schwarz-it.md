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
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Schwarz IT Agentic Access
  operation_count: 3
  slug: schwarz-it-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: http://localhost:3001
  baseurl_source: spec
  description: The health-probe API from Schwarz IT — 1 operation(s) for health-probe.
  name: Schwarz IT Health Probe API
  slug: schwarz-it-health-probe-api
- baseURL: http://localhost:3001
  baseurl_source: spec
  description: The lintings API from Schwarz IT — 1 operation(s) for lintings.
  name: Schwarz IT Lintings API
  slug: schwarz-it-lintings-api
- baseURL: http://localhost:3001
  baseurl_source: spec
  description: The rules API from Schwarz IT — 1 operation(s) for rules.
  name: Schwarz IT Rules API
  slug: schwarz-it-rules-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/schwarz-it/security/schwarz-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schwarz-it-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/schwarz-it/agentic-access/schwarz-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schwarz-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/rules/schwarz-it-rules.yml
  title: ''
  type: Spectral
  url: rules/schwarz-it-rules.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/json-ld/schwarz-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schwarz-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/schwarz-it/vocabulary/schwarz-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schwarz-it-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/schwarz-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/data-model/schwarz-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schwarz-it-data-model.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/components/schwarz-it-components.yml
  title: ''
  type: Components
  url: components/schwarz-it-components.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/conventions/schwarz-it-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schwarz-it-conventions.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/lifecycle/schwarz-it-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/schwarz-it-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/errors/schwarz-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schwarz-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schwarz-it/conformance/schwarz-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schwarz-it-conformance.yml
- group: other
  href: https://artifacts.apis.io/schwarz-it/overlays/schwarz-it-api-linter-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/schwarz-it-api-linter-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/schwarz-it/hosts/schwarz-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schwarz-it-hosts.yml
- group: build
  href: https://artifacts.apis.io/schwarz-it/packages/schwarz-it-packages.yml
  title: ''
  type: SDKs
  url: packages/schwarz-it-packages.yml
- group: build
  href: https://artifacts.apis.io/schwarz-it/packages/schwarz-it-packages.yml
  title: ''
  type: Packages
  url: packages/schwarz-it-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobs.schwarz/en/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://jobs.schwarz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SchwarzIT
- group: build
  title: api-linter-rules (Schwarz Spectral API ruleset)
  type: GitHubRepository
  url: https://github.com/SchwarzIT/api-linter-rules
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/schwarzit/onyx
created: '2026-10-09'
description: Schwarz IT (Schwarz IT KG, Neckarsulm, Germany) is the IT service company of the Schwarz Group (Lidl, Kaufland), describing itself on GitHub as "the technological heartbeat of the companies of Schwarz Group". It is listed as an affiliated company of Schwarz Digits, the group's IT and digital division, and hosts the Schwarz Digits website. Its public GitHub organization publishes the Schwarz API rule definitions for the Spectral API linter (api-linter-rules), a Spectral IntelliJ plugin, an API-linting-as-a-service project, a Kotlin RFC 9457 problem-details library, community STACKIT Go client and Terraform provider, and SAP/ABAP open-source components.
image: https://avatars.githubusercontent.com/u/25613864?v=4
json_schemas:
- name: CreateLintingDto
  property_count: 2
  slug: schwarz-it-create-linting-dto
- name: CreatedLintingDto
  property_count: 5
  slug: schwarz-it-created-linting-dto
jsonld:
- class_count: 5
  name: Schwarz It Context
  property_count: 18
  slug: schwarz-it-context
layout: provider
modified: '2026-10-09'
name: Schwarz IT
nav: Providers
network: true
overview: 'Schwarz IT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health Probe API, Lintings API, and Rules API. Tagged areas include Company, API Governance, API Linting, Spectral, and OpenAPI.


  The Schwarz IT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Schwarz IT Plans Pricing
  plan_count: 0
  slug: schwarz-it-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Schwarz IT Rate Limits
  slug: schwarz-it-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Schwarz IT API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: schwarz-it-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 8.7
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/schwarz-it/schwarz-it-2026-10-11T125550.png
security:
- kind: authentication
  name: Schwarz IT Authentication
  slug: schwarz-it-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Schwarz IT Domain Security
  slug: schwarz-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lint-an-openapi-spec
  slug: schwarz-it-lint-an-openapi-spec
  url: https://artifacts.apis.io/schwarz-it/skills/schwarz-it-lint-an-openapi-spec.md
slug: schwarz-it
tags:
- Company
- API Governance
- API Linting
- Spectral
- OpenAPI
- Retail
- Germany
website: https://jobs.schwarz
---
