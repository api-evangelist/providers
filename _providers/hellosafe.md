---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://atlas.hellosafe.com/api/v1/travel
  baseurl_source: declared
  description: Server-to-server conversion postback.
  name: HelloSafe Conversion API
  slug: hellosafe-conversion-api
- baseURL: https://atlas.hellosafe.com/api/v1/travel
  baseurl_source: declared
  description: Turn a chosen offer into a tracked, attributed subscription link.
  name: HelloSafe Links API
  slug: hellosafe-links-api
- baseURL: https://atlas.hellosafe.com/api/v1/travel
  baseurl_source: declared
  description: Price a trip and read the catalogue vocabulary.
  name: HelloSafe Quotes API
  slug: hellosafe-quotes-api
- baseURL: https://atlas.hellosafe.com/api/v1/travel
  baseurl_source: declared
  description: Coverage gaps and ranked sell arguments from a traveller profile and a bank card.
  name: HelloSafe Coach API
  slug: hellosafe-coach-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/hellosafe/security/hellosafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellosafe-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hellosafe/capabilities/hellosafe-capability-edges.yml
  title: HelloSafe Business Capability Map
  type: CapabilityMap
  url: capabilities/hellosafe-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hellosafe/well-known/hellosafe-provider-apis.json
  title: ''
  type: APIsJSON
  url: well-known/hellosafe-provider-apis.json
- group: start
  href: https://artifacts.apis.io/hellosafe/well-known/hellosafe-api-onboarding.json
  title: ''
  type: Onboarding
  url: well-known/hellosafe-api-onboarding.json
- group: agent
  href: https://artifacts.apis.io/hellosafe/llms/hellosafe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hellosafe-llms.txt
- group: company
  title: ''
  type: Website
  url: https://hellosafe.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atlas.hellosafe.com/platform/api
- group: commercial
  href: https://artifacts.apis.io/hellosafe/terms/hellosafe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hellosafe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hellosafe/privacy/hellosafe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hellosafe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hellosafe/eligibility/hellosafe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hellosafe-eligibility.yml
created: '2026-08-25'
description: HelloSafe distributes travel insurance through APIs, under the Atlas platform at atlas.hellosafe.com. The Travel Insurance API returns multi-insurer pricing, tracked attributed links and a pre-sale coverage assessment, aimed at travel agencies, tour operators, OTAs, booking engines and travel apps. A second surface, the Coach API, sits alongside it. The contract is an OpenAPI 3.1 document of 4 operations and 8 schemas, and requests are HMAC-SIGNED rather than bearing a plain API key — three headers, AtlasKeyId, AtlasTimestamp and AtlasSignature, which is materially stronger than what most providers this size ship.
layout: provider
mcp_servers:
- description: Remote MCP server at hellosafe.com over HTTP.
  name: HelloSafe MCP Server
  slug: hellosafe
modified: '2026-08-25'
name: HelloSafe
nav: Providers
network: true
overview: 'HelloSafe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Conversion API, Links API, Quotes API, and 1 more. Tagged areas include Travel Insurance, Insurance Distribution, Pricing, and Travel.


  The HelloSafe catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: HelloSafe API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: hellosafe-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 16.6
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 13.6
    contract_quality: 68.0
    developer_ergonomics: 25.6
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 36.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hellosafe/hellosafe-2026-09-02T145720.png
security:
- kind: domain-security
  name: HelloSafe Domain Security
  slug: hellosafe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hellosafe
tags:
- Travel Insurance
- Insurance Distribution
- Pricing
- Travel
website: https://hellosafe.com
---
