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
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for iTechSmart platform, documented at the developer portal.
  name: iTechSmart API
  slug: api
- baseURL: https://api.itechsmart.dev
  baseurl_source: declared
  description: 'iTechSmart API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iTechSmart API
  slug: itechsmart-dev-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/itechsmart-dev/plans/itechsmart-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itechsmart-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/itechsmart-dev/rules/itechsmart-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/itechsmart-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/itechsmart-dev/json-ld/itechsmart-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itechsmart-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/itechsmart-dev/vocabulary/itechsmart-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itechsmart-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/itechsmart-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/itechsmart-dev/data-model/itechsmart-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itechsmart-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/itechsmart-dev/changelog/itechsmart-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/itechsmart-dev-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://itechsmart.dev/security
- group: design
  href: https://artifacts.apis.io/itechsmart-dev/conformance/itechsmart-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itechsmart-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itechsmart-dev/llms/itechsmart-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itechsmart-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/itechsmart-dev/a2a/itechsmart-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/itechsmart-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/itechsmart-dev/well-known/itechsmart-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itechsmart-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/itechsmart-dev/hosts/itechsmart-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itechsmart-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/itechsmart-dev/vendors/itechsmart-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itechsmart-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itechsmart.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://itechsmart.dev/security
- group: operate
  title: ''
  type: Roadmap
  url: https://itechsmart.dev/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itechsmart.dev/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://itechsmart.dev/news
- group: start
  title: ''
  type: Login
  url: https://itechsmart.dev/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://itechsmart.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://itechsmart.dev/blog
- group: auth
  href: https://artifacts.apis.io/itechsmart-dev/security/itechsmart-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/itechsmart-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/itechsmart-dev/security/itechsmart-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itechsmart-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itechsmart.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://itechsmart.dev/pricing
coverage:
  checked: '2026-11-12'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 522
    url: https://api.itechsmart.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: iTechSmart provides autonomous IT operations through its UAIO platform, offering automated detection, ticketing, decision-making, and execution of fixes with cryptographic proof of actions. The solution continuously monitors infrastructure, services, databases, and logs, generating alerts and automatically resolving incidents while maintaining an auditable trail. It integrates with 66 MCP tools and supports AI-driven automation, aiming to reduce MTTR and improve reliability for modern cloud environments.
json_schemas:
- name: GetV1IncidentsLatestResponse
  property_count: 5
  slug: itechsmart-dev-get-v1-incidents-latest-response
jsonld:
- class_count: 1
  name: Itechsmart Dev Context
  property_count: 5
  slug: itechsmart-dev-context
layout: provider
modified: '2026-11-12'
name: iTechSmart
nav: Providers
network: true
overview: 'iTechSmart is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Ops, Artificial Intelligence, Monitoring, and Automation.


  The iTechSmart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iTechSmart''s developer surface includes changelog, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: iTechSmart Plans Pricing
  plan_count: 12
  slug: itechsmart-dev-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: iTechSmart API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: itechsmart-dev-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 36.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.2
    catalog_earned_first_party: 12.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 8.6
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itechsmart-dev/itechsmart-dev-2026-12-08T221416.png
security:
- kind: domain-security
  name: iTechSmart Domain Security
  slug: itechsmart-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: iTechSmart Trust Center
  slug: itechsmart-dev-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP
slug: itechsmart-dev
tags:
- Company
- Autonomous Ops
- Artificial Intelligence
- Monitoring
- Automation
website: https://itechsmart.dev/
---
