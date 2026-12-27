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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Roamflat Agentic Access
  operation_count: 2
  slug: roamflat-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://roamflat.com/wp-json/roamflat
  baseurl_source: declared
  description: roamflat Flat configurator API providing read‑only tools for shop facts, destinations, flats, quoting, pricing, recommendations, trip planning and checkout initiation.
  name: Flat Configurator
  slug: flat-configurator
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/roamflat-com/agentic-access/roamflat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roamflat-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/roamflat-com/rules/roamflat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roamflat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roamflat-com/json-ld/roamflat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roamflat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roamflat-com/vocabulary/roamflat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roamflat-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roamflat-com/data-model/roamflat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roamflat-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/roamflat-com/security/roamflat-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/roamflat-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/roamflat-com/errors/roamflat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roamflat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roamflat-com/conformance/roamflat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roamflat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roamflat-com/llms/roamflat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roamflat-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/roamflat-com/mcp/roamflat-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roamflat-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/roamflat-com/well-known/roamflat-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roamflat-com-security.txt
- group: agent
  href: https://artifacts.apis.io/roamflat-com/well-known/roamflat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roamflat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/roamflat-com/hosts/roamflat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roamflat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roamflat-com/vendors/roamflat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roamflat-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roamflat-com/security/roamflat-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roamflat-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roamflat-com/security/roamflat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roamflat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roamflat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roamflat.com/en-us/
- group: commercial
  title: ''
  type: Legal
  url: https://roamflat.com/en-us/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roamflat.com/en-us/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roamflat.com/en-us/terms/
- group: operate
  title: ''
  type: Contact
  url: https://roamflat.com/en-us/contact/
created: '2026-11-23'
description: Roamflat, a brand of ibiPoint Ltd based in London, offers a prepaid mobile-data‑only travel eSIM called the Flat. Customers select a country, speed (5‑50 Mbps), and number of days, paying a single flat price per day. The service provides unlimited data with no caps or fair‑use limits, includes hotspot capability, and works on compatible iPhone and Android devices without requiring an account or app. Roamflat supports 32 languages and local currencies, covering over 150 destinations worldwide.
image: https://roamflat.com/assets/OG-roamflat.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: roamflat-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: roamflat-com-json-rpc-response
jsonld:
- class_count: 11
  name: Roamflat Com Context
  property_count: 34
  slug: roamflat-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at roamflat.com.
  name: Roamflat MCP Server
  slug: roamflat-com-mcp-yml
modified: '2026-11-23'
name: Roamflat
nav: Providers
network: true
overview: 'Roamflat is listed with 1 API on the [APIs.io](https://apis.io/) network: Flat Configurator. Tagged areas include Travel, eSIM, Mobile Data, Prepaid, and Unlimited.


  The Roamflat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Roamflat''s developer surface includes documentation, legal docs, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Roamflat API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: roamflat-com-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 9.3
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Roamflat Domain Security
  slug: roamflat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Roamflat Vulnerability Disclosure
  slug: roamflat-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roamflat-com
tags:
- Travel
- eSIM
- Mobile Data
- Prepaid
- Unlimited
website: https://roamflat.com/
---
