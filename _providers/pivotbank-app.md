---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PivotBank Agentic Access
  operation_count: 2
  slug: pivotbank-app-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pivotbank.app
  baseurl_source: declared
  description: The Meta API from PivotBank — 1 operation(s) for meta.
  name: PivotBank Meta API
  slug: pivotbank-app-meta-api
- baseURL: https://pivotbank.app
  baseurl_source: declared
  description: The Statements API from PivotBank — 1 operation(s) for statements.
  name: PivotBank Statements API
  slug: pivotbank-app-statements-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/pivotbank-app/capabilities/pivotbank-app-capability-edges.yml
  title: PivotBank Business Capability Map
  type: CapabilityMap
  url: capabilities/pivotbank-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pivotbank-app/agentic-access/pivotbank-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pivotbank-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pivotbank-app/plans/pivotbank-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pivotbank-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pivotbank-app/rules/pivotbank-app-rules.yml
  title: ''
  type: Spectral
  url: rules/pivotbank-app-rules.yml
- group: design
  href: https://artifacts.apis.io/pivotbank-app/json-ld/pivotbank-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pivotbank-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/pivotbank-app/vocabulary/pivotbank-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pivotbank-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pivotbank-app/data-model/pivotbank-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pivotbank-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/pivotbank-app/conventions/pivotbank-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pivotbank-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/pivotbank-app/conventions/pivotbank-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pivotbank-app-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://pivotbank.app/privacy
- group: design
  href: https://artifacts.apis.io/pivotbank-app/errors/pivotbank-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pivotbank-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pivotbank-app/conformance/pivotbank-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pivotbank-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pivotbank-app/llms/pivotbank-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pivotbank-app-llms.txt
- group: other
  href: https://artifacts.apis.io/pivotbank-app/a2a/pivotbank-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pivotbank-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/pivotbank-app/well-known/pivotbank-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pivotbank-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pivotbank-app/well-known/pivotbank-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pivotbank-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pivotbank-app/hosts/pivotbank-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pivotbank-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pivotbank-app/vendors/pivotbank-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pivotbank-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pivotbank.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pivotbank.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pivotbank.app/pricing
- group: start
  title: ''
  type: Login
  url: https://pivotbank.app/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://pivotbank.app/blog
- group: auth
  href: https://artifacts.apis.io/pivotbank-app/authentication/pivotbank-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pivotbank-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pivotbank-app/security/pivotbank-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pivotbank-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pivotbank-app/security/pivotbank-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pivotbank-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pivotbank.app/
created: '2026-11-21'
description: PivotBank provides a browser‑based bank statement converter that transforms PDF statements into Excel, CSV or JSON without ever uploading the file. It supports over a thousand banks worldwide, offers free preview conversions, paid unlocks for full statements, and a Pro tier with API access and batch processing. The service runs entirely in the user’s browser, ensuring privacy and security.
image: https://pivotbank.app/opengraph-image
json_schemas:
- name: ApiIndex
  property_count: 8
  slug: pivotbank-app-api-index
- name: Statement
  property_count: 7
  slug: pivotbank-app-statement
jsonld:
- class_count: 5
  name: Pivotbank App Context
  property_count: 32
  slug: pivotbank-app-context
layout: provider
modified: '2026-11-21'
name: PivotBank
nav: Providers
network: true
overview: 'PivotBank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Meta API and Statements API. Tagged areas include Finance, Banking, PDF Conversion, and Privacy.


  The PivotBank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PivotBank''s developer surface includes pricing, engineering blog, authentication, and 24 more developer resources.'
plans:
- name: PivotBank Plans Pricing
  plan_count: 2
  slug: pivotbank-app-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PivotBank API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: pivotbank-app-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 20.4
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.47
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.2
    catalog_earned_first_party: 8.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PivotBank Authentication
  slug: pivotbank-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PivotBank Domain Security
  slug: pivotbank-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PivotBank Vulnerability Disclosure
  slug: pivotbank-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pivotbank-app
tags:
- Finance
- Banking
- PDF Conversion
- Privacy
website: https://pivotbank.app/
---
