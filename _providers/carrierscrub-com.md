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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CarrierScrub Agentic Access
  operation_count: 4
  slug: carrierscrub-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://carrierscrub.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Authority History API from CarrierScrub — 1 operation(s) for authority history.
  name: CarrierScrub Authority History API
  slug: carrierscrub-com-authority-history-api
- baseURL: https://carrierscrub.com
  baseurl_source: declared
  description: The Batch API from CarrierScrub — 1 operation(s) for batch.
  name: CarrierScrub Batch API
  slug: carrierscrub-com-batch-api
- baseURL: https://carrierscrub.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Fmcsa Activity API from CarrierScrub — 1 operation(s) for fmcsa activity.
  name: CarrierScrub Fmcsa Activity API
  slug: carrierscrub-com-fmcsa-activity-api
- baseURL: https://carrierscrub.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Lookup API from CarrierScrub — 1 operation(s) for lookup.
  name: CarrierScrub Lookup API
  slug: carrierscrub-com-lookup-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/carrierscrub-com/capabilities/carrierscrub-com-capability-edges.yml
  title: CarrierScrub Business Capability Map
  type: CapabilityMap
  url: capabilities/carrierscrub-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/carrierscrub-com/agentic-access/carrierscrub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carrierscrub-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/carrierscrub-com/plans/carrierscrub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carrierscrub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carrierscrub-com/rules/carrierscrub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/carrierscrub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/carrierscrub-com/json-ld/carrierscrub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carrierscrub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/carrierscrub-com/vocabulary/carrierscrub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carrierscrub-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/carrierscrub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/carrierscrub-com/data-model/carrierscrub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carrierscrub-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/carrierscrub-com/errors/carrierscrub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carrierscrub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carrierscrub-com/conformance/carrierscrub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carrierscrub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carrierscrub-com/llms/carrierscrub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carrierscrub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/carrierscrub-com/mcp/carrierscrub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/carrierscrub-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/carrierscrub-com/well-known/carrierscrub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carrierscrub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/carrierscrub-com/hosts/carrierscrub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carrierscrub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/carrierscrub-com/vendors/carrierscrub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carrierscrub-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://carrierscrub.com/news
- group: start
  title: ''
  type: Login
  url: https://carrierscrub.com/sign-in
- group: auth
  href: https://artifacts.apis.io/carrierscrub-com/authentication/carrierscrub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carrierscrub-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carrierscrub-com/security/carrierscrub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carrierscrub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carrierscrub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://carrierscrub.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://carrierscrub.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://carrierscrub.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://carrierscrub.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://carrierscrub.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carrierscrub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carrierscrub.com/privacy
- group: commercial
  href: https://artifacts.apis.io/carrierscrub-com/terms/carrierscrub-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carrierscrub-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carrierscrub-com/privacy/carrierscrub-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carrierscrub-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carrierscrub-com/eligibility/carrierscrub-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carrierscrub-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carrierscrub-com/ai-preferences/carrierscrub-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carrierscrub-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carrierscrub-com/data-license/carrierscrub-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carrierscrub-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://carrierscrub.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://carrierscrub.com/openapi.json
  - status: 401
    url: https://carrierscrub.com/mcp
  - status: 200
    url: https://carrierscrub.com/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: CarrierScrub provides FMCSA carrier vetting services for freight brokers. Users can enter a USDOT or MC number or upload a list to receive dated GO, CAUTION, or STOP verdicts on operating authority, insurance, out‑of‑service orders, safety and crash records, and other FMCSA filings. The service offers three free checks per day without an account and subscription plans that add batch uploads, watchlist alerts, and unlimited API lookups.
finops:
- has_sources: true
  method: derived
  name: CarrierScrub Finops
  primary_unit: ''
  service_category: ''
  slug: carrierscrub-com-finops
  template: true
image: https://carrierscrub.com/logos/og-image.png
json_schemas:
- name: Verdict
  property_count: 14
  slug: carrierscrub-com-verdict
jsonld:
- class_count: 1
  name: Carrierscrub Com Context
  property_count: 14
  slug: carrierscrub-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at carrierscrub.com.
  name: CarrierScrub MCP Server
  slug: carrierscrub-com-mcp-yml
modified: '2026-11-03'
name: CarrierScrub
nav: Providers
network: true
overview: 'CarrierScrub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authority History API, Batch API, Fmcsa Activity API, and 1 more. Tagged areas include Carrier Vetting, Freight Brokerage, and FMCSA Data.


  The CarrierScrub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CarrierScrub''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 27 more developer resources.'
plans:
- name: CarrierScrub Plans Pricing
  plan_count: 4
  slug: carrierscrub-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: CarrierScrub API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: carrierscrub-com-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.53
  coverage:
    artifact_dirs: 35
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 50.5
    discoverability: 78.3
    operational_transparency: 0.0
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CarrierScrub Authentication
  slug: carrierscrub-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CarrierScrub Domain Security
  slug: carrierscrub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carrierscrub-com
tags:
- Carrier Vetting
- Freight Brokerage
- FMCSA Data
website: https://carrierscrub.com/
---
