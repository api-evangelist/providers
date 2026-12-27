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
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: adorsys Agentic Access
  operation_count: 27
  slug: adorsys-agentic-access
  summary_line: 27 operations · 12 acting
api_count: 13
apis:
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The admin-api-controller API from adorsys — 2 operation(s) for admin-api-controller.
  name: adorsys Admin API Controller API
  slug: adorsys-admin-api-controller-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The Auth State Consent Authorization API from adorsys — 1 operation(s) for auth state consent authorization.
  name: adorsys Auth State Consent Authorization API
  slug: adorsys-auth-state-consent-authorization-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The From ASPSP Consent Authorization API from adorsys — 2 operation(s) for from aspsp consent authorization.
  name: adorsys From ASPSP Consent Authorization API
  slug: adorsys-from-aspsp-consent-authorization-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The Psu Authentication and consent approval API from adorsys — 2 operation(s) for psu authentication and consent approval.
  name: adorsys Psu Authentication and consent approval API
  slug: adorsys-psu-authentication-and-consent-approval-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The Psu Authentication API from adorsys — 3 operation(s) for psu authentication.
  name: adorsys Psu Authentication API
  slug: adorsys-psu-authentication-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The TPP Banking API Account information service (AIS) API from adorsys — 6 operation(s) for tpp banking api account information service (ais).
  name: adorsys TPP Banking API Account information service (AIS) API
  slug: adorsys-tpp-banking-api-account-information-service-ais-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The TPP Banking API Payment Status (PIS) API from adorsys — 3 operation(s) for tpp banking api payment status (pis).
  name: adorsys TPP Banking API Payment Status (PIS) API
  slug: adorsys-tpp-banking-api-payment-status-pis-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The TPP Banking API Single Payment (PIS) API from adorsys — 1 operation(s) for tpp banking api single payment (pis).
  name: adorsys TPP Banking API Single Payment (PIS) API
  slug: adorsys-tpp-banking-api-single-payment-pis-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The TppBankSearch API from adorsys — 2 operation(s) for tppbanksearch.
  name: adorsys Tpp Bank Search API
  slug: adorsys-tppbanksearch-api
- baseURL: https://{your-gateway-host}
  baseurl_source: declared
  description: The Update Consent Authorization API from adorsys — 2 operation(s) for update consent authorization.
  name: adorsys Update Consent Authorization API
  slug: adorsys-update-consent-authorization-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/adorsys/capabilities/adorsys-capability-edges.yml
  title: adorsys Business Capability Map
  type: CapabilityMap
  url: capabilities/adorsys-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adorsys/agentic-access/adorsys-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adorsys-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adorsys/rules/adorsys-rules.yml
  title: ''
  type: Spectral
  url: rules/adorsys-rules.yml
- group: design
  href: https://artifacts.apis.io/adorsys/json-ld/adorsys-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adorsys-context.jsonld
- group: design
  href: https://artifacts.apis.io/adorsys/vocabulary/adorsys-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adorsys-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adorsys/data-model/adorsys-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adorsys-data-model.yml
- group: design
  href: https://artifacts.apis.io/adorsys/errors/adorsys-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adorsys-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adorsys/conformance/adorsys-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adorsys-conformance.yml
- group: other
  href: https://artifacts.apis.io/adorsys/hosts/adorsys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adorsys-hosts.yml
- group: other
  href: https://artifacts.apis.io/adorsys/vendors/adorsys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adorsys-vendors.yml
- group: build
  href: https://artifacts.apis.io/adorsys/packages/adorsys-packages.yml
  title: ''
  type: SDKs
  url: packages/adorsys-packages.yml
- group: build
  href: https://artifacts.apis.io/adorsys/packages/adorsys-packages.yml
  title: ''
  type: Packages
  url: packages/adorsys-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adorsys.com/legal-notice/
- group: auth
  href: https://artifacts.apis.io/adorsys/authentication/adorsys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adorsys-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adorsys/security/adorsys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adorsys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adorsys.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adorsys
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adorsys.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://adorsys.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adorsys/
- group: docs
  title: ''
  type: Documentation
  url: https://adorsys.github.io/open-banking-gateway/doc/develop/
created: '2026-11-24'
description: 'adorsys GmbH & Co. KG is a Nuremberg-based technology company providing software engineering, cloud, cyber security, AI/data and digital finance & identity services. Its developer surface is open source on GitHub: the Open Banking Gateway (a self-hosted PSD2 TPP gateway with admin, authentication, consent, account-information, payment-initiation and bank-search REST APIs), the XS2A NextGenPSD2 implementation and sandbox, keycloak-config-cli and Datasafe.'
json_schemas:
- name: BankData
  property_count: 2
  slug: adorsys-bank-data
- name: PageBankData
  property_count: 10
  slug: adorsys-page-bank-data
- name: PsuAuthBody
  property_count: 2
  slug: adorsys-psu-auth-body
- name: PsuAuthRequest
  property_count: 3
  slug: adorsys-psu-auth-request
jsonld:
- class_count: 62
  name: Adorsys Context
  property_count: 213
  slug: adorsys-context
layout: provider
modified: '2026-11-24'
name: adorsys
nav: Providers
network: true
overview: 'adorsys publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Admin API Controller API, Auth State Consent Authorization API, From ASPSP Consent Authorization API, and 7 more. Tagged areas include Company, Open Banking, PSD2, Open Source, and Identity.


  The adorsys catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  adorsys'' developer surface includes authentication, support, documentation, and 18 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: adorsys API Rules
  rule_count: 47
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 8
  slug: adorsys-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 20.4
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.14
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 60.5
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adorsys/adorsys-2026-12-08T091211.png
security:
- kind: authentication
  name: adorsys Authentication
  slug: adorsys-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: adorsys Domain Security
  slug: adorsys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: adorsys
tags:
- Company
- Open Banking
- PSD2
- Open Source
- Identity
- Software Engineering
- Fintech
website: https://adorsys.com/
---
