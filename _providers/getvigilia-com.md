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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Vigilia Agentic Access
  operation_count: 11
  slug: getvigilia-com-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.getvigilia.com/v1
  baseurl_source: declared
  description: Who the token belongs to.
  name: Vigilia Account API
  slug: getvigilia-com-account-api
- baseURL: https://app.getvigilia.com/v1
  baseurl_source: declared
  description: The apps Vigilia watches for you.
  name: Vigilia Apps API
  slug: getvigilia-com-apps-api
- baseURL: https://app.getvigilia.com/v1
  baseurl_source: declared
  description: Every error group Vigilia recorded, diagnosed or not.
  name: Vigilia Errors API
  slug: getvigilia-com-errors-api
- baseURL: https://app.getvigilia.com/v1
  baseurl_source: declared
  description: Diagnosed problems, in plain language, with a fix prompt.
  name: Vigilia Incidents API
  slug: getvigilia-com-incidents-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/getvigilia-com/capabilities/getvigilia-com-capability-edges.yml
  title: Vigilia Business Capability Map
  type: CapabilityMap
  url: capabilities/getvigilia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getvigilia-com/agentic-access/getvigilia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getvigilia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getvigilia-com/rules/getvigilia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getvigilia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getvigilia-com/json-ld/getvigilia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getvigilia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getvigilia-com/vocabulary/getvigilia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getvigilia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getvigilia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getvigilia-com/data-model/getvigilia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getvigilia-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getvigilia-com/security/getvigilia-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getvigilia-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getvigilia-com/errors/getvigilia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getvigilia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getvigilia-com/conformance/getvigilia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getvigilia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getvigilia-com/llms/getvigilia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvigilia-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getvigilia-com/well-known/getvigilia-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getvigilia-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getvigilia-com/well-known/getvigilia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvigilia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getvigilia-com/hosts/getvigilia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getvigilia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getvigilia-com/vendors/getvigilia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getvigilia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getvigilia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getvigilia.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://getvigilia.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getvigilia
- group: auth
  href: https://artifacts.apis.io/getvigilia-com/authentication/getvigilia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getvigilia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getvigilia-com/security/getvigilia-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getvigilia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getvigilia-com/security/getvigilia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvigilia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvigilia.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getvigilia/vigilia-agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getvigilia/vigilia-claude-plugin
created: '2026-11-10'
description: Vigilia provides AI‑powered incident monitoring and observability for live applications. It watches your app, explains problems in plain language, and hands fixes to your AI assistants such as Lovable, Bolt, Cursor, and Claude Code. The platform aims to keep services running smoothly by turning alerts into actionable steps and confirming resolutions with real traffic.
image: https://getvigilia.com/og-image.png
json_schemas:
- name: AppHealth
  property_count: 12
  slug: getvigilia-com-app-health
- name: App
  property_count: 9
  slug: getvigilia-com-app
- name: ErrorGroup
  property_count: 16
  slug: getvigilia-com-error-group
- name: IncidentDetail
  property_count: 28
  slug: getvigilia-com-incident-detail
- name: Incident
  property_count: 24
  slug: getvigilia-com-incident
- name: Me
  property_count: 3
  slug: getvigilia-com-me
jsonld:
- class_count: 5
  name: Getvigilia Com Context
  property_count: 45
  slug: getvigilia-com-context
layout: provider
modified: '2026-11-10'
name: Vigilia
nav: Providers
network: true
overview: 'Vigilia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Apps API, Errors API, and 1 more. Tagged areas include Artificial Intelligence, Monitoring, DevOps, Observability, and Company.


  The Vigilia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vigilia''s developer surface includes API reference, authentication, and 23 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Vigilia API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: getvigilia-com-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getvigilia-com/getvigilia-com-2026-12-08T212241.png
security:
- kind: authentication
  name: Vigilia Authentication
  slug: getvigilia-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vigilia Domain Security
  slug: getvigilia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vigilia Vulnerability Disclosure
  slug: getvigilia-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-apps
  slug: getvigilia-com-list-apps
  url: https://artifacts.apis.io/getvigilia-com/skills/getvigilia-com-list-apps.md
slug: getvigilia-com
tags:
- Artificial Intelligence
- Monitoring
- DevOps
- Observability
- Company
website: https://getvigilia.com/
---
