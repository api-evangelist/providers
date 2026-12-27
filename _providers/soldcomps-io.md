---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SoldComps.io Agentic Access
  operation_count: 2
  slug: soldcomps-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: eBay sold comps API providing median, quartiles and up to 200 recent sales per query.
  name: Sold Comps API
  slug: sold-comps
- baseURL: https://www.soldcomps.io/v1
  baseurl_source: declared
  description: The Account API from SoldComps.io — 1 operation(s) for account.
  name: SoldComps.io Account API
  slug: soldcomps-io-account-api
- baseURL: https://www.soldcomps.io/v1
  baseurl_source: declared
  description: Completed eBay sales for a keyword
  name: SoldComps.io Sold comps API
  slug: soldcomps-io-sold-comps-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/soldcomps-io/capabilities/soldcomps-io-capability-edges.yml
  title: SoldComps.io Business Capability Map
  type: CapabilityMap
  url: capabilities/soldcomps-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soldcomps-io/agentic-access/soldcomps-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soldcomps-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/soldcomps-io/plans/soldcomps-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soldcomps-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/soldcomps-io/rules/soldcomps-io-rules.yml
  title: ''
  type: Spectral
  url: rules/soldcomps-io-rules.yml
- group: design
  href: https://artifacts.apis.io/soldcomps-io/json-ld/soldcomps-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soldcomps-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/soldcomps-io/vocabulary/soldcomps-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soldcomps-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soldcomps-io/data-model/soldcomps-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soldcomps-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/soldcomps-io/security/soldcomps-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/soldcomps-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soldcomps-io/authentication/soldcomps-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soldcomps-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/soldcomps-io/errors/soldcomps-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soldcomps-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soldcomps-io/conformance/soldcomps-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soldcomps-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soldcomps-io/llms/soldcomps-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soldcomps-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/soldcomps-io/well-known/soldcomps-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/soldcomps-io-security.txt
- group: agent
  href: https://artifacts.apis.io/soldcomps-io/well-known/soldcomps-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soldcomps-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/soldcomps-io/hosts/soldcomps-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soldcomps-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/soldcomps-io/vendors/soldcomps-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soldcomps-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soldcomps-io/security/soldcomps-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soldcomps-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soldcomps-io/security/soldcomps-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldcomps-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soldcomps.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.soldcomps.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.soldcomps.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.soldcomps.io/docs#quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.soldcomps.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soldcomps.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.soldcomps.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soldcomps.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soldcomps.io/privacy
created: '2026-11-14'
description: SoldComps.io provides an API delivering eBay sold price data for items across US, UK, and DE markets. It offers up to 200 sales per request, with free tier credits and paid plans for higher volume. The service returns median, middle range, and outlier‑filtered pricing information, helping businesses and resellers assess market values. Documentation, pricing, and blog resources are available on the site.
image: https://www.soldcomps.io/og/default.jpg
jsonld:
- class_count: 4
  name: Soldcomps Io Context
  property_count: 29
  slug: soldcomps-io-context
layout: provider
modified: '2026-11-14'
name: SoldComps.io
nav: Providers
network: true
overview: 'SoldComps.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Account API, Sold comps API, and 1 more. Tagged areas include eBay, Pricing, Data, and Marketplace.


  The SoldComps.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoldComps.io''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 20 more developer resources.'
plans:
- name: SoldComps.io Plans Pricing
  plan_count: 5
  slug: soldcomps-io-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SoldComps.io API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: soldcomps-io-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    base: 49.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 41.9
    discoverability: 82.1
    operational_transparency: 9.5
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SoldComps.io Authentication
  slug: soldcomps-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SoldComps.io Domain Security
  slug: soldcomps-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SoldComps.io Vulnerability Disclosure
  slug: soldcomps-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: soldcomps-io
tags:
- eBay
- Pricing
- Data
- Marketplace
website: https://www.soldcomps.io
---
