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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Dutch Government API Register Agentic Access
  operation_count: 32
  slug: developer-overheid-nl-agentic-access
  summary_line: 32 operations · 19 acting
api_count: 2
apis:
- baseURL: https://apis.developer.overheid.nl
  baseurl_source: declared
  description: Schema-register API v1 provides access to the Dutch Government API register schema services.
  name: Schema-register API
  slug: schema-register-api
- baseURL: https://apis.developer.overheid.nl
  baseurl_source: declared
  description: Tools API provides utility endpoints for the Dutch Government API register.
  name: Tools API
  slug: tools-api
artifact_total: 22
common:
- group: auth
  href: https://artifacts.apis.io/developer-overheid-nl/well-known/developer-overheid-nl-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/developer-overheid-nl-www-security.txt
- group: agent
  href: https://artifacts.apis.io/developer-overheid-nl/agentic-access/developer-overheid-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/developer-overheid-nl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/developer-overheid-nl/rules/developer-overheid-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/developer-overheid-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/developer-overheid-nl/json-ld/developer-overheid-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/developer-overheid-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/developer-overheid-nl/vocabulary/developer-overheid-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/developer-overheid-nl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/developer-overheid-nl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/developer-overheid-nl/data-model/developer-overheid-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/developer-overheid-nl-data-model.yml
- group: build
  href: https://artifacts.apis.io/developer-overheid-nl/cli/developer-overheid-nl-cli.yml
  title: ''
  type: CLI
  url: cli/developer-overheid-nl-cli.yml
- group: operate
  href: https://artifacts.apis.io/developer-overheid-nl/changelog/developer-overheid-nl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/developer-overheid-nl-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ncsc.nl/dienstverlening/kwetsbaarheid-melden-cvd
- group: design
  href: https://artifacts.apis.io/developer-overheid-nl/errors/developer-overheid-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/developer-overheid-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/developer-overheid-nl/conformance/developer-overheid-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/developer-overheid-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/developer-overheid-nl/llms/developer-overheid-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/developer-overheid-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/developer-overheid-nl/well-known/developer-overheid-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/developer-overheid-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/developer-overheid-nl/hosts/developer-overheid-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/developer-overheid-nl-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.overheid.nl/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/developer-overheid-nl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.overheid.nl/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.overheid.nl/kennisbank/leidraad/hergebruik/richtlijn-onboarding
- group: auth
  href: https://artifacts.apis.io/developer-overheid-nl/scopes/developer-overheid-nl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/developer-overheid-nl-scopes.yml
- group: auth
  href: https://artifacts.apis.io/developer-overheid-nl/authentication/developer-overheid-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/developer-overheid-nl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/developer-overheid-nl/security/developer-overheid-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/developer-overheid-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/developer-overheid-nl/security/developer-overheid-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/developer-overheid-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apis.developer.overheid.nl
- group: docs
  title: ''
  type: Documentation
  url: https://apis.developer.overheid.nl/apis/90szfOzDg
created: '2026-12-10'
description: The Dutch Government API Register, hosted at developer.overheid.nl, provides a centralized catalogue of public APIs offered by various Dutch governmental organisations. It enables developers to discover, explore, and access APIs for services such as statistics, permits, and open data, supporting transparency and digital innovation across the Netherlands.
image: https://apis.developer.overheid.nl/don-api-register-social-card.png
json_schemas:
- name: AgendaEventInput
  property_count: 6
  slug: developer-overheid-nl-agenda-event-input
- name: AgendaEvent
  property_count: 11
  slug: developer-overheid-nl-agenda-event
- name: FilterGroup
  property_count: 7
  slug: developer-overheid-nl-filter-group
- name: ModelsKeycloakClientResult
  property_count: 1
  slug: developer-overheid-nl-models-keycloak-client-result
- name: ModelsLintResult
  property_count: 8
  slug: developer-overheid-nl-models-lint-result
- name: OasInput
  property_count: 3
  slug: developer-overheid-nl-oas-input
- name: Organisation summary
  property_count: 2
  slug: developer-overheid-nl-organisation-summary
- name: SchemaDetail
  property_count: 24
  slug: developer-overheid-nl-schema-detail
- name: SchemaPost
  property_count: 5
  slug: developer-overheid-nl-schema-post
- name: SchemaSummary
  property_count: 21
  slug: developer-overheid-nl-schema-summary
- name: UntrustClientInput
  property_count: 1
  slug: developer-overheid-nl-untrust-client-input
jsonld:
- class_count: 25
  name: Developer Overheid Nl Context
  property_count: 72
  slug: developer-overheid-nl-context
layout: provider
modified: '2026-12-10'
name: Dutch Government API Register
nav: Providers
network: true
overview: 'Dutch Government API Register is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Schema-register API and Tools API. Tagged areas include Government, Netherlands, Open Data, and Transparency.


  The Dutch Government API Register catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dutch Government API Register''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, and 20 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Dutch Government API Register API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 7
    warn: 4
  slug: developer-overheid-nl-rules
scopes:
- name: Dutch Government API Register Scopes
  scope_count: 7
  slug: developer-overheid-nl-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 13.3
      score: 38.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dutch Government API Register Authentication
  slug: developer-overheid-nl-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Dutch Government API Register Domain Security
  slug: developer-overheid-nl-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dutch Government API Register Vulnerability Disclosure
  slug: developer-overheid-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: developer-overheid-nl-manage-categories
  slug: developer-overheid-nl-manage-categories
  url: https://artifacts.apis.io/developer-overheid-nl/skills/developer-overheid-nl-manage-categories.md
- name: developer-overheid-nl-tools-workflow
  slug: developer-overheid-nl-tools-workflow
  url: https://artifacts.apis.io/developer-overheid-nl/skills/developer-overheid-nl-tools-workflow.md
slug: developer-overheid-nl
tags:
- Government
- Netherlands
- Open Data
- Transparency
website: https://apis.developer.overheid.nl
---
