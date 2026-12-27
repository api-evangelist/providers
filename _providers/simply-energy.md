---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Simply Energy Agentic Access
  operation_count: 27
  slug: simply-energy-agentic-access
  summary_line: 27 operations
api_count: 2
apis:
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: Simply Energy Data Holder Customers API
  slug: simply-energy-data-holder-customers-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: Simply Energy Data Holder Operations API
  slug: simply-energy-data-holder-operations-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: Simply Energy Distributed Energy Resources API
  slug: simply-energy-distributed-energy-resources-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: Simply Energy Electricity Service Points API
  slug: simply-energy-electricity-service-points-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: Simply Energy Electricity Usage API
  slug: simply-energy-electricity-usage-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: Simply Energy Account Balances API
  slug: simply-energy-energy-account-balances-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: Simply Energy Account Billing API
  slug: simply-energy-energy-account-billing-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Energy Account endpoints
  name: Simply Energy Accounts API
  slug: simply-energy-energy-accounts-api
- baseURL: https://cdr.energymadeeasy.gov.au/engie/cds-au/v1
  baseurl_source: declared
  description: Energy Plan endpoints
  name: Simply Energy Plans API
  slug: simply-energy-energy-plans-api
artifact_total: 41
collections:
- collection_type: open
  name: CDR Common API
  slug: open-simply-energy-cds-common
- collection_type: open
  name: CDR Energy API
  slug: open-simply-energy-cds-energy
common:
- group: design
  href: https://artifacts.apis.io/simply-energy/rules/simply-energy-rules.yml
  title: ''
  type: Spectral
  url: rules/simply-energy-rules.yml
- group: design
  href: https://artifacts.apis.io/simply-energy/json-ld/simply-energy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simply-energy-context.jsonld
- group: design
  href: https://artifacts.apis.io/simply-energy/vocabulary/simply-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simply-energy-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/simply-energy/hosts/simply-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simply-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/simply-energy/vendors/simply-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simply-energy-vendors.yml
- group: other
  href: https://artifacts.apis.io/simply-energy/overlays/simply-energy-cds-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simply-energy-cds-energy-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/simply-energy/skills/simply-energy-compare-energy-plans.md
  title: ''
  type: AgentSkill
  url: skills/simply-energy-compare-energy-plans.md
- group: other
  href: https://artifacts.apis.io/simply-energy/overlays/simply-energy-cds-common-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simply-energy-cds-common-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/simply-energy/skills/simply-energy-check-data-holder-health.md
  title: ''
  type: AgentSkill
  url: skills/simply-energy-check-data-holder-health.md
- group: agent
  href: https://artifacts.apis.io/simply-energy/skills/simply-energy-retrieve-consumer-energy-data.md
  title: ''
  type: AgentSkill
  url: skills/simply-energy-retrieve-consumer-energy-data.md
- group: agent
  href: https://artifacts.apis.io/simply-energy/mcp/simply-energy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/simply-energy-mcp.yml
- group: auth
  href: https://artifacts.apis.io/simply-energy/security/simply-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simply-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/simply-energy/agentic-access/simply-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simply-energy-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.simplyenergy.com.au/
- group: company
  title: ''
  type: Website
  url: https://engie.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://engie.com.au/help-centre/cdr-policy
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#energy-apis
- group: start
  title: ''
  type: Registry
  url: https://api.cdr.gov.au/cdr-register/v1/energy/data-holders/brands/summary
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/engie-australia-new-zealand/
- group: operate
  title: ''
  type: HelpCenter
  url: https://engie.com.au/help-centre
- group: company
  title: ''
  type: Blog
  url: https://engie.com.au/media-news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engie.com.au/help-centre/policies-and-commitments/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engie.com.au/help-centre/policies-and-commitments/terms-of-use
- group: auth
  href: https://artifacts.apis.io/simply-energy/authentication/simply-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simply-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simply-energy/scopes/simply-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simply-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/simply-energy/conventions/simply-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simply-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/simply-energy/errors/simply-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simply-energy-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/simply-energy/rate-limits/simply-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simply-energy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/simply-energy/lifecycle/simply-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simply-energy-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://public.cdr.engie.com.au/cds-au/v1/discovery/status
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#endpoint-version-schedule
- group: operate
  href: https://artifacts.apis.io/simply-energy/changelog/simply-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simply-energy-changelog.yml
- group: design
  href: https://artifacts.apis.io/simply-energy/conformance/simply-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simply-energy-conformance.yml
- group: design
  href: https://artifacts.apis.io/simply-energy/data-model/simply-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simply-energy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/simply-energy/well-known/simply-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simply-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/simply-energy/security/simply-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simply-energy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.engie.com/en/cert/
- group: agent
  href: https://artifacts.apis.io/simply-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-27'
description: Simply Energy is the former brand of the Australian electricity and gas retailer that now trades as ENGIE, operated by IPower Pty Ltd (ACN 111 267 228) and IPower 2 Pty Ltd (ABN 24 070 374 293) trading as ENGIE (ABN 67 269 241 237), together with Simply Energy Solutions Pty Ltd. The business carried the Simply Energy name for seventeen years before rebranding to ENGIE in April 2024, and supplies more than 700,000 residential and business accounts across Victoria, South Australia, New South Wales, Queensland and Western Australia. It sits on the retail tier of the National Electricity Market value chain, buying wholesale energy and billing end customers, rather than in generation, transmission or distribution. Its API posture is entirely a product of statutory mandate, and in this case the mandate is genuinely implemented rather than merely claimed. The company is a designated Consumer Data Right energy data holder (data holder provider number DH002028) and is listed on the live
  CDR Register under the ENGIE brand. Its unauthenticated CDR Generic Plans endpoint, hosted for it by the Australian Energy Regulator's Energy Made Easy service, returns 2,452 real ENGIE tariff plans conforming to the Consumer Data Standards energy schemas, and its own registered public base URI serves the Consumer Data Standards discovery endpoints with correct x-v version negotiation. Everything else is closed. Customer usage, billing, service point and DER data are available only to ACCC accredited data recipients with explicit consumer consent, there is no developer portal, no self-serve API keys, no published OpenID Connect discovery document, and no open grid, market or system data of any kind.
json_schemas:
- name: EnergyAccountDetailResponseV4
  property_count: 3
  slug: simply-energy-energy-account-detail-response-v4
- name: EnergyAccountListResponseV2
  property_count: 3
  slug: simply-energy-energy-account-list-response-v2
- name: EnergyBalanceListResponse
  property_count: 3
  slug: simply-energy-energy-balance-list-response
- name: EnergyBalanceResponse
  property_count: 3
  slug: simply-energy-energy-balance-response
- name: EnergyBillingListResponseV3
  property_count: 3
  slug: simply-energy-energy-billing-list-response-v3
- name: EnergyConcessionsResponse
  property_count: 3
  slug: simply-energy-energy-concessions-response
- name: EnergyDerDetailResponse
  property_count: 3
  slug: simply-energy-energy-der-detail-response
- name: EnergyDerListResponse
  property_count: 3
  slug: simply-energy-energy-der-list-response
- name: EnergyInvoiceListResponse
  property_count: 3
  slug: simply-energy-energy-invoice-list-response
- name: EnergyPaymentScheduleResponse
  property_count: 3
  slug: simply-energy-energy-payment-schedule-response
- name: EnergyPlanListResponse
  property_count: 3
  slug: simply-energy-energy-plan-list-response
- name: EnergyPlanResponseV3
  property_count: 3
  slug: simply-energy-energy-plan-response-v3
- name: EnergyServicePointDetailResponseV2
  property_count: 3
  slug: simply-energy-energy-service-point-detail-response-v2
- name: EnergyServicePointListResponseV2
  property_count: 3
  slug: simply-energy-energy-service-point-list-response-v2
- name: EnergyUsageListResponse
  property_count: 3
  slug: simply-energy-energy-usage-list-response
- name: ResponseCommonCustomerDetailV2
  property_count: 3
  slug: simply-energy-response-common-customer-detail-v2
- name: ResponseCommonCustomer
  property_count: 3
  slug: simply-energy-response-common-customer
- name: ResponseCommonDiscoveryStatus
  property_count: 3
  slug: simply-energy-response-common-discovery-status
- name: ResponseDiscoveryOutagesList
  property_count: 3
  slug: simply-energy-response-discovery-outages-list
jsonld:
- class_count: 120
  name: Simply Energy Context
  property_count: 302
  slug: simply-energy-context
layout: provider
modified: '2026-09-16'
name: Simply Energy
nav: Providers
network: true
overview: 'Simply Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data Holder Customers API, Data Holder Operations API, Distributed Energy Resources API, and 6 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Gas.


  The Simply Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Simply Energy''s developer surface includes documentation, API reference, engineering blog, authentication, changelog, and 33 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 14
  name: Simply Energy Rate Limits
  slug: simply-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Simply Energy API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: simply-energy-rules
scopes:
- name: Simply Energy Scopes
  scope_count: 13
  slug: simply-energy-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 13.2
      score: 33.9
      weight: 0.15
    base: 45.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.89
  coverage:
    artifact_dirs: 34
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 63.5
    developer_ergonomics: 36.6
    discoverability: 62.5
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/simply-energy/simply-energy-2026-08-17T125320.png
security:
- kind: authentication
  name: Simply Energy Authentication
  slug: simply-energy-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 0 schemes
- kind: domain-security
  name: Simply Energy Domain Security
  slug: simply-energy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Simply Energy Vulnerability Disclosure
  slug: simply-energy-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Check ENGIE CDR data-holder health and outages
  slug: simply-energy-check-data-holder-health
  url: https://artifacts.apis.io/simply-energy/skills/simply-energy-check-data-holder-health.md
- name: Compare ENGIE (formerly Simply Energy) retail energy plans
  slug: simply-energy-compare-energy-plans
  url: https://artifacts.apis.io/simply-energy/skills/simply-energy-compare-energy-plans.md
- name: Retrieve a consumer's ENGIE energy accounts, usage and billing (accredited only)
  slug: simply-energy-retrieve-consumer-energy-data
  url: https://artifacts.apis.io/simply-energy/skills/simply-energy-retrieve-consumer-energy-data.md
slug: simply-energy
tags:
- Energy
- Australia
- Utilities
- Electricity
- Gas
- Energy Retail
- Consumer Data Right
- CDR
- Smart Metering
- Energy Markets
website: https://www.simplyenergy.com.au/
---
