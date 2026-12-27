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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: malibou Agentic Access
  operation_count: 12
  slug: malibou-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.malibou.com/api/public/v1
  baseurl_source: declared
  description: Absences endpoints
  name: malibou Absences API
  slug: malibou-absences-api
- baseURL: https://app.malibou.com/api/public/v1
  baseurl_source: declared
  description: Collaborators endpoints
  name: malibou Collaborators API
  slug: malibou-collaborators-api
- baseURL: https://app.malibou.com/api/public/v1
  baseurl_source: declared
  description: Contracts endpoints
  name: malibou Contracts API
  slug: malibou-contracts-api
- baseURL: https://app.malibou.com/api/public/v1
  baseurl_source: declared
  description: Reports endpoints
  name: malibou Reports API
  slug: malibou-reports-api
- baseURL: https://app.malibou.com/api/public/v1
  baseurl_source: declared
  description: Work Locations endpoints
  name: malibou Work Locations API
  slug: malibou-work-locations-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/malibou/agentic-access/malibou-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/malibou-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/malibou/rules/malibou-rules.yml
  title: ''
  type: Spectral
  url: rules/malibou-rules.yml
- group: design
  href: https://artifacts.apis.io/malibou/json-ld/malibou-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/malibou-context.jsonld
- group: design
  href: https://artifacts.apis.io/malibou/vocabulary/malibou-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/malibou-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/malibou/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/malibou/data-model/malibou-data-model.yml
  title: ''
  type: DataModel
  url: data-model/malibou-data-model.yml
- group: design
  href: https://artifacts.apis.io/malibou/conventions/malibou-conventions.yml
  title: ''
  type: Conventions
  url: conventions/malibou-conventions.yml
- group: auth
  href: https://artifacts.apis.io/malibou/authentication/malibou-authentication.yml
  title: ''
  type: Authentication
  url: authentication/malibou-authentication.yml
- group: design
  href: https://artifacts.apis.io/malibou/lifecycle/malibou-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/malibou-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/malibou/errors/malibou-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/malibou-problem-types.yml
- group: design
  href: https://artifacts.apis.io/malibou/conformance/malibou-conformance.yml
  title: ''
  type: Conformance
  url: conformance/malibou-conformance.yml
- group: agent
  href: https://artifacts.apis.io/malibou/llms/malibou-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/malibou-llms.txt
- group: other
  href: https://artifacts.apis.io/malibou/a2a/malibou-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/malibou-a2a.yml
- group: auth
  href: https://artifacts.apis.io/malibou/well-known/malibou-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/malibou-app-security.txt
- group: agent
  href: https://artifacts.apis.io/malibou/well-known/malibou-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/malibou-well-known.yml
- group: other
  href: https://artifacts.apis.io/malibou/hosts/malibou-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/malibou-hosts.yml
- group: other
  href: https://artifacts.apis.io/malibou/vendors/malibou-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/malibou-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.malibou.com/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://help.malibou.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.malibou.com/politique-de-confidentialite
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.malibou.com/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.malibou.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.malibou.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.malibou.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.malibou.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.malibou.com/api-reference/collaborators/get-collaborators
- group: auth
  href: https://artifacts.apis.io/malibou/security/malibou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malibou-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.malibou.com
created: '2026-12-21'
description: malibou is a French SaaS platform that unifies HR management and payroll processing. It centralizes employee records, absences, expense notes, interviews, and DSN reporting, offering expert‑backed payroll production through a secure, web‑based interface.
image: https://cdn.prod.website-files.com/6983708ca20bdc8f32b0956b/69a9926c03f2f0264406dfe4_Logo_Malibou.png
jsonld:
- class_count: 13
  name: Malibou Context
  property_count: 8
  slug: malibou-context
layout: provider
modified: '2026-12-21'
name: malibou
nav: Providers
network: true
overview: 'malibou publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Absences API, Collaborators API, Contracts API, and 2 more. Tagged areas include Human Resources, Payroll, Software-as-a-Service, French, and Company.


  The malibou catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  malibou''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, documentation, API reference, and 21 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: malibou API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: malibou-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: malibou Authentication
  slug: malibou-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: malibou Domain Security
  slug: malibou-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: malibou-absences-create-and-list
  slug: malibou-absences-create-and-list
  url: https://artifacts.apis.io/malibou/skills/malibou-absences-create-and-list.md
- name: malibou-create-and-retrieve-collaborator
  slug: malibou-create-and-retrieve-collaborator
  url: https://artifacts.apis.io/malibou/skills/malibou-create-and-retrieve-collaborator.md
- name: malibou-work-locations-manage
  slug: malibou-work-locations-manage
  url: https://artifacts.apis.io/malibou/skills/malibou-work-locations-manage.md
slug: malibou
tags:
- Human Resources
- Payroll
- Software-as-a-Service
- French
- Company
website: https://www.malibou.com
---
