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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: apiguru-app Agentic Access
  operation_count: 11
  slug: apiguru-app-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://dash.apiguru.app/api/v1
  baseurl_source: declared
  description: The Amazon Data API from apiguru-app — 11 operation(s) for amazon data.
  name: apiguru-app Amazon Data API
  slug: apiguru-app-amazon-data-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/apiguru-app/capabilities/apiguru-app-capability-edges.yml
  title: apiguru-app Business Capability Map
  type: CapabilityMap
  url: capabilities/apiguru-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apiguru-app/agentic-access/apiguru-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiguru-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/apiguru-app/rules/apiguru-app-rules.yml
  title: ''
  type: Spectral
  url: rules/apiguru-app-rules.yml
- group: design
  href: https://artifacts.apis.io/apiguru-app/json-ld/apiguru-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiguru-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/apiguru-app/vocabulary/apiguru-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiguru-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apiguru-app/data-model/apiguru-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiguru-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiguru-app/errors/apiguru-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiguru-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiguru-app/conformance/apiguru-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiguru-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiguru-app/llms/apiguru-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiguru-app-llms.txt
- group: other
  href: https://artifacts.apis.io/apiguru-app/a2a/apiguru-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/apiguru-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/apiguru-app/well-known/apiguru-app-agent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apiguru-app-agent-security.txt
- group: agent
  href: https://artifacts.apis.io/apiguru-app/well-known/apiguru-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiguru-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiguru-app/hosts/apiguru-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiguru-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiguru-app/vendors/apiguru-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiguru-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://dash.apiguru.app/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dash.apiguru.app/privacy
- group: auth
  href: https://artifacts.apis.io/apiguru-app/authentication/apiguru-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiguru-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apiguru-app/security/apiguru-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiguru-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiguru.app/
- group: other
  href: https://artifacts.apis.io/apiguru-app/privacy/apiguru-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiguru-app-privacy-policy.yml
created: '2026-10-30'
description: Apiguru.app provides a real‑time Amazon data API that delivers product details, pricing, reviews, seller analytics and inventory information across all Amazon marketplaces. It offers a free tier with 100 requests per month and paid plans for higher volume, targeting developers, arbitrage traders, brand owners and data‑driven businesses. The service emphasizes speed, reliability and easy integration via clean JSON responses and a no‑code dashboard.
jsonld:
- class_count: 1
  name: Apiguru App Context
  property_count: 11
  slug: apiguru-app-context
layout: provider
modified: '2026-10-30'
name: apiguru-app
nav: Providers
network: true
overview: 'apiguru-app publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Amazon Data API. Tagged areas include Company, Data, Amazon, Real-Time, and Integration.


  The apiguru-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  apiguru-app''s developer surface includes signup flow, authentication, and 18 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: apiguru-app API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: apiguru-app-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 35.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 11.6
    discoverability: 80.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apiguru-app/apiguru-app-2026-11-03T120947.png
security:
- kind: authentication
  name: apiguru-app Authentication
  slug: apiguru-app-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: apiguru-app Domain Security
  slug: apiguru-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apiguru-app
tags:
- Company
- Data
- Amazon
- Real-Time
- Integration
website: https://apiguru.app/
---
