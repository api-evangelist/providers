---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: PremiumPin Agentic Access
  operation_count: 18
  slug: premiumpin-com-agentic-access
  summary_line: 18 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.premiumpin.com
  baseurl_source: declared
  description: API-key management (session-authed)
  name: PremiumPin Keys API
  slug: premiumpin-com-keys-api
- baseURL: https://api.premiumpin.com
  baseurl_source: declared
  description: Health, schema, and usage
  name: PremiumPin Meta API
  slug: premiumpin-com-meta-api
- baseURL: https://api.premiumpin.com
  baseurl_source: declared
  description: Search + point lookup
  name: PremiumPin Query API
  slug: premiumpin-com-query-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/premiumpin-com/capabilities/premiumpin-com-capability-edges.yml
  title: PremiumPin Business Capability Map
  type: CapabilityMap
  url: capabilities/premiumpin-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/premiumpin-com/agentic-access/premiumpin-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/premiumpin-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/premiumpin-com/plans/premiumpin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/premiumpin-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/rules/premiumpin-com-rules.yml
  title: ''
  type: Spectral
  url: rules/premiumpin-com-rules.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/json-ld/premiumpin-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/premiumpin-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/premiumpin-com/vocabulary/premiumpin-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/premiumpin-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/premiumpin-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/data-model/premiumpin-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/premiumpin-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/conventions/premiumpin-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/premiumpin-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/conventions/premiumpin-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/premiumpin-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/premiumpin-com/authentication/premiumpin-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/premiumpin-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/premiumpin-com/lifecycle/premiumpin-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/premiumpin-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/lifecycle/premiumpin-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/premiumpin-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/errors/premiumpin-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/premiumpin-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/premiumpin-com/conformance/premiumpin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/premiumpin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/premiumpin-com/llms/premiumpin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/premiumpin-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/premiumpin-com/well-known/premiumpin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/premiumpin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/premiumpin-com/hosts/premiumpin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/premiumpin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/premiumpin-com/vendors/premiumpin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/premiumpin-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://premiumpin.com/signup/
- group: start
  title: ''
  type: GettingStarted
  url: https://premiumpin.com/developers/quickstart/#main
- group: auth
  href: https://artifacts.apis.io/premiumpin-com/security/premiumpin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premiumpin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://premiumpin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://premiumpin.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://premiumpin.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://premiumpin.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://premiumpin.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://premiumpin.com/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://premiumpin.com/openapi.json
  - status: null
    url: https://api.premiumpin.com/openapi.json
  - status: 401
    url: https://api.premiumpin.com/mcp
  - status: 200
    url: https://premiumpin.com/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: PremiumPin provides AI‑enhanced property list generation by accessing government parcel records via a paid HTTPS API and MCP. Users can query available fields, retrieve up to 1 000 000 records per month, and export CSVs of up to 5 000 rows per request. The service is positioned for AI assistants to build property lists for outreach, prospecting, and research, with strict usage limits and privacy safeguards.
image: https://premiumpin.com/og-image.png
json_schemas:
- name: CountyCoverage
  property_count: 10
  slug: premiumpin-com-county-coverage
- name: CoverageMatrix
  property_count: 7
  slug: premiumpin-com-coverage-matrix
- name: Parcel
  property_count: 91
  slug: premiumpin-com-parcel
- name: QueryRequest
  property_count: 8
  slug: premiumpin-com-query-request
- name: QueryResponse
  property_count: 13
  slug: premiumpin-com-query-response
- name: ScopeCoverage
  property_count: 6
  slug: premiumpin-com-scope-coverage
jsonld:
- class_count: 12
  name: Premiumpin Com Context
  property_count: 162
  slug: premiumpin-com-context
layout: provider
modified: '2026-11-21'
name: PremiumPin
nav: Providers
network: true
overview: 'PremiumPin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Keys API, Meta API, and Query API. Tagged areas include Property Data, AI Integration, Real Estate, Software-as-a-Service, and Government Records.


  The PremiumPin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PremiumPin''s developer surface includes authentication, signup flow, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: PremiumPin Plans Pricing
  plan_count: 2
  slug: premiumpin-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PremiumPin API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 2
  slug: premiumpin-com-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.16
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PremiumPin Authentication
  slug: premiumpin-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PremiumPin Domain Security
  slug: premiumpin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: premiumpin-com-manage-keys
  slug: premiumpin-com-manage-keys
  url: https://artifacts.apis.io/premiumpin-com/skills/premiumpin-com-manage-keys.md
- name: premiumpin-com-query-parcels
  slug: premiumpin-com-query-parcels
  url: https://artifacts.apis.io/premiumpin-com/skills/premiumpin-com-query-parcels.md
slug: premiumpin-com
tags:
- Property Data
- AI Integration
- Real Estate
- Software-as-a-Service
- Government Records
website: https://premiumpin.com/
---
