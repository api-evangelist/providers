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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Alinta Energy Agentic Access
  operation_count: 27
  slug: alinta-energy-agentic-access
  summary_line: 27 operations
api_count: 2
apis:
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: Alinta Energy Data Holder Customers API
  slug: alinta-energy-data-holder-customers-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: Alinta Energy Data Holder Operations API
  slug: alinta-energy-data-holder-operations-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: Alinta Energy Distributed Energy Resources API
  slug: alinta-energy-distributed-energy-resources-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: Alinta Energy Electricity Service Points API
  slug: alinta-energy-electricity-service-points-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: Alinta Energy Electricity Usage API
  slug: alinta-energy-electricity-usage-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: Alinta Energy Account Balances API
  slug: alinta-energy-energy-account-balances-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: Alinta Energy Account Billing API
  slug: alinta-energy-energy-account-billing-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Energy Account endpoints
  name: Alinta Energy Accounts API
  slug: alinta-energy-energy-accounts-api
- baseURL: https://public.cdr.alintaenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Energy Plan endpoints
  name: Alinta Energy Plans API
  slug: alinta-energy-energy-plans-api
artifact_total: 39
collections:
- collection_type: open
  name: CDR Common API
  slug: open-alinta-energy-cds-common-api
- collection_type: open
  name: CDR Energy API
  slug: open-alinta-energy-cds-energy-api
common:
- group: design
  href: https://artifacts.apis.io/alinta-energy/rules/alinta-energy-rules.yml
  title: ''
  type: Spectral
  url: rules/alinta-energy-rules.yml
- group: design
  href: https://artifacts.apis.io/alinta-energy/json-ld/alinta-energy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alinta-energy-context.jsonld
- group: design
  href: https://artifacts.apis.io/alinta-energy/vocabulary/alinta-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alinta-energy-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/alinta-energy/hosts/alinta-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alinta-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/alinta-energy/integrations/alinta-energy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alinta-energy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alinta-energy/vendors/alinta-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alinta-energy-vendors.yml
- group: other
  href: https://artifacts.apis.io/alinta-energy/capabilities/alinta-energy-capability-edges.yml
  title: Alinta Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/alinta-energy-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/alinta-energy/security/alinta-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alinta-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alinta-energy/agentic-access/alinta-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alinta-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alinta-energy/authentication/alinta-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alinta-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alinta-energy/scopes/alinta-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alinta-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/alinta-energy/conventions/alinta-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alinta-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/alinta-energy/errors/alinta-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alinta-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alinta-energy/lifecycle/alinta-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alinta-energy-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://public.cdr.alintaenergy.com.au/cds-au/v1/discovery/status
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: operate
  href: https://artifacts.apis.io/alinta-energy/rate-limits/alinta-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alinta-energy-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/alinta-energy/changelog/alinta-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alinta-energy-changelog.yml
- group: design
  href: https://artifacts.apis.io/alinta-energy/conformance/alinta-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alinta-energy-conformance.yml
- group: design
  href: https://artifacts.apis.io/alinta-energy/data-model/alinta-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alinta-energy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/alinta-energy/well-known/alinta-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alinta-energy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alinta-energy/mcp/alinta-energy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alinta-energy-mcp.yml
- group: other
  href: https://artifacts.apis.io/alinta-energy/overlays/alinta-energy-cds-energy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alinta-energy-cds-energy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/alinta-energy/overlays/alinta-energy-cds-common-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alinta-energy-cds-common-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alinta-energy/skills/alinta-energy-plan-catalogue.md
  title: ''
  type: AgentSkill
  url: skills/alinta-energy-plan-catalogue.md
- group: agent
  href: https://artifacts.apis.io/alinta-energy/skills/alinta-energy-cdr-availability.md
  title: ''
  type: AgentSkill
  url: skills/alinta-energy-cdr-availability.md
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#energy-apis
- group: operate
  title: ''
  type: Support
  url: https://www.alintaenergy.com.au/help-and-support/help-and-support/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alintaenergy.com.au/help-and-support/terms-and-conditions/website-terms-and-conditions
- group: other
  title: ''
  type: ConsumerDataRight
  url: https://www.alintaenergy.com.au/help-and-support/terms-and-conditions/consumer-data-right-cdr/consumer-data-right-policy
- group: company
  title: ''
  type: Website
  url: https://www.alintaenergy.com.au/
- group: other
  title: ''
  type: ConsumerDataRight
  url: https://www.alintaenergy.com.au/help-and-support/terms-and-conditions/consumer-data-right-cdr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alintaenergy.com.au/help-and-support/terms-and-conditions/privacy-policy
- group: other
  title: ''
  type: APIStandards
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: start
  title: ''
  type: Registry
  url: https://api.cdr.gov.au/cdr-register/v1/energy/data-holders/brands/summary
- group: other
  title: ''
  type: Regulator
  url: https://www.cdr.gov.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AlintaEnergy
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/alinta-energy
- group: operate
  title: ''
  type: Status
  url: https://public.cdr.alintaenergy.com.au/cds-au/v1/discovery/status
coverage:
  checked: '2026-12-07'
  detail: No Alinta-owned OpenAPI spec was found; attempts to fetch common spec URLs returned 404 or were blocked.
  evidence:
  - status: 404
    url: https://api.cdr.gov.au/openapi.json
  - status: 404
    url: https://public.cdr.alintaenergy.com.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-27'
description: 'Alinta Energy is one of Australia''s largest integrated energy retailers and generators, owned by Hong Kong-based Chow Tai Fook Enterprises, supplying electricity and gas to more than a million homes and businesses across Western Australia, South Australia, Victoria, New South Wales and Queensland while operating an owned and contracted generation portfolio of roughly 3,000 MW spanning gas, coal, wind, solar and battery storage, plus the Lumo Energy retail brand. It sits at the retail end of the value chain — the tier the Australian Consumer Data Right binds. Alinta is a designated and live CDR energy data holder: its own public base URI https://public.cdr.alintaenergy.com.au serves the standards-conformant discovery endpoints (confirmed HTTP 200), and 493 of its energy plans are published anonymously through the CDR generic plan data channel — but that plan channel is hosted by the Australian Energy Regulator''s Energy Made Easy platform, not by Alinta. Its API posture is
  therefore honestly summarised as mandate-implemented but developer-closed: everything of substance sits behind ACCC accreditation and consumer consent, Alinta publishes no developer portal, no self-serve API, no proprietary OpenAPI and no open grid or market data of its own.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alinta-energy.png
json_schemas:
- name: EnergyAccountDetailResponseV4
  property_count: 3
  slug: alinta-energy-energy-account-detail-response-v4
- name: EnergyAccountListResponseV2
  property_count: 3
  slug: alinta-energy-energy-account-list-response-v2
- name: EnergyBalanceListResponse
  property_count: 3
  slug: alinta-energy-energy-balance-list-response
- name: EnergyBalanceResponse
  property_count: 3
  slug: alinta-energy-energy-balance-response
- name: EnergyBillingListResponseV3
  property_count: 3
  slug: alinta-energy-energy-billing-list-response-v3
- name: EnergyConcessionsResponse
  property_count: 3
  slug: alinta-energy-energy-concessions-response
- name: EnergyDerDetailResponse
  property_count: 3
  slug: alinta-energy-energy-der-detail-response
- name: EnergyDerListResponse
  property_count: 3
  slug: alinta-energy-energy-der-list-response
- name: EnergyInvoiceListResponse
  property_count: 3
  slug: alinta-energy-energy-invoice-list-response
- name: EnergyPaymentScheduleResponse
  property_count: 3
  slug: alinta-energy-energy-payment-schedule-response
- name: EnergyPlanListResponse
  property_count: 3
  slug: alinta-energy-energy-plan-list-response
- name: EnergyPlanResponseV3
  property_count: 3
  slug: alinta-energy-energy-plan-response-v3
- name: EnergyServicePointDetailResponseV2
  property_count: 3
  slug: alinta-energy-energy-service-point-detail-response-v2
- name: EnergyServicePointListResponseV2
  property_count: 3
  slug: alinta-energy-energy-service-point-list-response-v2
- name: EnergyUsageListResponse
  property_count: 3
  slug: alinta-energy-energy-usage-list-response
- name: ResponseCommonCustomerDetailV2
  property_count: 3
  slug: alinta-energy-response-common-customer-detail-v2
- name: ResponseCommonCustomer
  property_count: 3
  slug: alinta-energy-response-common-customer
- name: ResponseCommonDiscoveryStatus
  property_count: 3
  slug: alinta-energy-response-common-discovery-status
- name: ResponseDiscoveryOutagesList
  property_count: 3
  slug: alinta-energy-response-discovery-outages-list
jsonld:
- class_count: 120
  name: Alinta Energy Context
  property_count: 306
  slug: alinta-energy-context
layout: provider
modified: '2026-09-16'
name: Alinta Energy
nav: Providers
network: true
overview: 'Alinta Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data Holder Customers API, Data Holder Operations API, Distributed Energy Resources API, and 6 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Gas.


  The Alinta Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alinta Energy''s developer surface includes authentication, changelog, documentation, API reference, support, status page, and 34 more developer resources.'
random_paper: 8
rate_limits:
- limit_count: 9
  name: Alinta Energy Rate Limits
  slug: alinta-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Alinta Energy API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: alinta-energy-rules
scopes:
- name: Alinta Energy Scopes
  scope_count: 11
  slug: alinta-energy-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 45.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.89
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
    - greater-china
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Alinta Energy Authentication
  slug: alinta-energy-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Alinta Energy Domain Security
  slug: alinta-energy-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: check-alinta-energy-cdr-availability-and-outages
  slug: alinta-energy-cdr-availability
  url: https://artifacts.apis.io/alinta-energy/skills/alinta-energy-cdr-availability.md
- name: retrieve-alinta-energy-plan-catalogue-cdr-generic-plan-data
  slug: alinta-energy-plan-catalogue
  url: https://artifacts.apis.io/alinta-energy/skills/alinta-energy-plan-catalogue.md
slug: alinta-energy
tags:
- Energy
- Australia
- Utilities
- Electricity
- Gas
- Energy Retail
- Consumer Data Right
- CDR
- Open Energy Data
- Smart Metering
- Renewables
- Generation
website: https://www.alintaenergy.com.au/
---
