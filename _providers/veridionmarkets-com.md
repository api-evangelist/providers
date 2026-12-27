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
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Veridion Markets Agentic Access
  operation_count: 15
  slug: veridionmarkets-com-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Measured dataset coverage and source split.
  name: Veridion Markets Coverage API
  slug: veridionmarkets-com-coverage-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Receipt-linked disclosure rows.
  name: Veridion Markets Disclosures API
  slug: veridionmarkets-com-disclosures-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Receipt-qualified OGE 278-T transaction lines.
  name: Veridion Markets Executive API
  slug: veridionmarkets-com-executive-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Licensed bulk snapshot delivery.
  name: Veridion Markets Exports API
  slug: veridionmarkets-com-exports-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: First-party SEC Form 4 transaction lines with EDGAR receipts.
  name: Veridion Markets Insiders API
  slug: veridionmarkets-com-insiders-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Lobbying Disclosure Act filings retrieved first-party from LDA.gov.
  name: Veridion Markets Lobbying API
  slug: veridionmarkets-com-lobbying-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Filer identity and row coverage.
  name: Veridion Markets Members API
  slug: veridionmarkets-com-members-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: The Service API from Veridion Markets, for service.
  name: Veridion Markets Service API
  slug: veridionmarkets-com-service-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Monthly SEC reports of stablecoin reserve funds, retrieved first-party from SEC EDGAR.
  name: Veridion Markets Stablecoin reserves API
  slug: veridionmarkets-com-stablecoin-reserves-api
- baseURL: https://www.veridionmarkets.com
  baseurl_source: declared
  description: Measured source and snapshot state.
  name: Veridion Markets Status API
  slug: veridionmarkets-com-status-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/veridionmarkets-com/capabilities/veridionmarkets-com-capability-edges.yml
  title: Veridion Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/veridionmarkets-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.veridionmarkets.com/data-api/docs
- group: agent
  href: https://artifacts.apis.io/veridionmarkets-com/agentic-access/veridionmarkets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veridionmarkets-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/veridionmarkets-com/plans/veridionmarkets-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veridionmarkets-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/rules/veridionmarkets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/veridionmarkets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/json-ld/veridionmarkets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veridionmarkets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/vocabulary/veridionmarkets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veridionmarkets-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veridionmarkets-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/data-model/veridionmarkets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veridionmarkets-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/veridionmarkets-com/changelog/veridionmarkets-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veridionmarkets-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/conventions/veridionmarkets-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veridionmarkets-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/veridionmarkets-com/security/veridionmarkets-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/veridionmarkets-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veridionmarkets-com/authentication/veridionmarkets-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veridionmarkets-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/errors/veridionmarkets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veridionmarkets-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veridionmarkets-com/conformance/veridionmarkets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veridionmarkets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veridionmarkets-com/llms/veridionmarkets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veridionmarkets-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/veridionmarkets-com/well-known/veridionmarkets-com-veridionmarkets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veridionmarkets-com-veridionmarkets-security.txt
- group: auth
  href: https://artifacts.apis.io/veridionmarkets-com/well-known/veridionmarkets-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veridionmarkets-com-security.txt
- group: agent
  href: https://artifacts.apis.io/veridionmarkets-com/well-known/veridionmarkets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veridionmarkets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/veridionmarkets-com/hosts/veridionmarkets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veridionmarkets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/veridionmarkets-com/vendors/veridionmarkets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veridionmarkets-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.veridionmarkets.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.veridionmarkets.com/data-api/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.veridionmarkets.com/data-api/quickstart
- group: auth
  href: https://artifacts.apis.io/veridionmarkets-com/security/veridionmarkets-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veridionmarkets-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veridionmarkets-com/security/veridionmarkets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veridionmarkets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.veridionmarkets.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.veridionmarkets.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veridionmarkets.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veridionmarkets.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veridionmarkets.com/privacy
created: '2026-11-27'
description: Veridion Markets provides a financial‑information platform that aggregates and displays Trump and Congress stock trades, insider filings, lobbying disclosures, and stablecoin reports. Users can browse live market data, explore relationship maps of insiders, holders, suppliers and customers, and access API endpoints for disclosures without needing an API key. The service offers free public access and paid membership tiers for deeper analytics and data exports.
image: https://www.veridionmarkets.com/og-image.png
json_schemas:
- name: DisclosureHistory
  property_count: 7
  slug: veridionmarkets-com-disclosure-history
- name: DisclosureLookup
  property_count: 6
  slug: veridionmarkets-com-disclosure-lookup
- name: DisclosurePage
  property_count: 9
  slug: veridionmarkets-com-disclosure-page
- name: InsiderPage
  property_count: 11
  slug: veridionmarkets-com-insider-page
- name: MemberDirectoryResponse
  property_count: 0
  slug: veridionmarkets-com-member-directory-response
- name: PublicCoverage
  property_count: 20
  slug: veridionmarkets-com-public-coverage
jsonld:
- class_count: 24
  name: Veridionmarkets Com Context
  property_count: 139
  slug: veridionmarkets-com-context
layout: provider
modified: '2026-11-27'
name: Veridion Markets
nav: Providers
network: true
overview: 'Veridion Markets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Coverage API, Disclosures API, Executive API, and 7 more. Tagged areas include Finance, Stock Market, Government Data, and Insider Trading.


  The Veridion Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veridion Markets'' developer surface includes documentation, changelog, authentication, getting-started guide, API reference, pricing, and 25 more developer resources.'
plans:
- name: Veridion Markets Plans Pricing
  plan_count: 3
  slug: veridionmarkets-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Veridion Markets API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 8
  slug: veridionmarkets-com-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    base: 53.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Veridion Markets Authentication
  slug: veridionmarkets-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Veridion Markets Domain Security
  slug: veridionmarkets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Veridion Markets Vulnerability Disclosure
  slug: veridionmarkets-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: veridionmarkets-com
tags:
- Finance
- Stock Market
- Government Data
- Insider Trading
website: https://www.veridionmarkets.com/
---
