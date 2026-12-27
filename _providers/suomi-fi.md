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
    pagination_ratio: paginated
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Suomi.fi Agentic Access
  operation_count: 32
  slug: suomi-fi-agentic-access
  summary_line: 32 operations
api_count: 1
apis:
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Connection joins [service](#tag/service) and [service channel](#tag/service-channel) together with many to many relationship. This means that same service can be accessed via multiple channels and sam
  name: Suomi.fi Connection API
  slug: suomi-fi-connection-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Countries endpoints
  name: Suomi.fi Countries API
  slug: suomi-fi-countries-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: A general description is a ready-made template intended as the basis for describing a [service](#tag/service). Using a general description reduces the amount of work needed to describe and update a se
  name: Suomi.fi General description API
  slug: suomi-fi-general-description-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Health check endpoints
  name: Suomi.fi Health check API
  slug: suomi-fi-health-check-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Industrial classes endpoints
  name: Suomi.fi Industrial classes API
  slug: suomi-fi-industrial-classes-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Languages endpoints
  name: Suomi.fi Languages API
  slug: suomi-fi-languages-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Life events endpoints
  name: Suomi.fi Life events API
  slug: suomi-fi-life-events-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Municipalities endpoints
  name: Suomi.fi Municipalities API
  slug: suomi-fi-municipalities-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Ontology terms endpoints
  name: Suomi.fi Ontology terms API
  slug: suomi-fi-ontology-terms-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: 'An organisation is used as background information explaining which organisation is responsible for a service or a service channel or for providing a service. Each [service](#tag/service) and [service '
  name: Suomi.fi Organization API
  slug: suomi-fi-organization-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Postal codes endpoints
  name: Suomi.fi Postal codes API
  slug: suomi-fi-postal-codes-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Regions endpoints
  name: Suomi.fi Regions API
  slug: suomi-fi-regions-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: The service is the central concept of PTV. The data of a service describes what kind of service the customer receives, for whom the service is intended and how the user can obtain the service. Service
  name: Suomi.fi Service API
  slug: suomi-fi-service-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: A service channel is a channel through which a customer can use a [service](#tag/service). A service channel is associated to a service via a [connection](#tag/connection). There are five different se
  name: Suomi.fi Service channel API
  slug: suomi-fi-service-channel-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Service classes endpoints
  name: Suomi.fi Service classes API
  slug: suomi-fi-service-classes-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Service collections are used to group [services](#tag/service) and [service channels](#tag/service-channel) together to create thematic groups.
  name: Suomi.fi Service collection API
  slug: suomi-fi-service-collection-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Target groups endpoints
  name: Suomi.fi Target groups API
  slug: suomi-fi-target-groups-api
- baseURL: https://api-gw.palvelutietovaranto.suomi.fi
  baseurl_source: declared
  description: Wellbeing services counties endpoints
  name: Suomi.fi Wellbeing services counties API
  slug: suomi-fi-wellbeing-services-counties-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/suomi-fi/capabilities/suomi-fi-capability-edges.yml
  title: Suomi.fi Business Capability Map
  type: CapabilityMap
  url: capabilities/suomi-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/suomi-fi/agentic-access/suomi-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suomi-fi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/rules/suomi-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/suomi-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/json-ld/suomi-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suomi-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/suomi-fi/vocabulary/suomi-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suomi-fi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/data-model/suomi-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suomi-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/conventions/suomi-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suomi-fi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/suomi-fi/security/suomi-fi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/suomi-fi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/lifecycle/suomi-fi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/suomi-fi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/errors/suomi-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suomi-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suomi-fi/conformance/suomi-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suomi-fi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/suomi-fi/well-known/suomi-fi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suomi-fi-security.txt
- group: agent
  href: https://artifacts.apis.io/suomi-fi/well-known/suomi-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suomi-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/suomi-fi/hosts/suomi-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suomi-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/suomi-fi/vendors/suomi-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suomi-fi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kehittajille.suomi.fi/services/e-authorizations/deployment/terms-and-conditions-of-suomi-fi-e-authorizations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kehittajille.suomi.fi/services/finnish-interoperability-platform/what-is-the-interoperability-platform/privacy-statement-for-the-interoperability-platform
- group: commercial
  title: Suomi.fi Payments pricing
  type: Pricing
  url: https://kehittajille.suomi.fi/services/payments/pricing
- group: commercial
  title: Suomi.fi Payments price list (State Treasury / Valtiokonttori)
  type: Pricing
  url: https://www.valtiokonttori.fi/en/services/services-for-the-economy-of-municipalities-and-well-being-areas/suomi-fi-payments-an-online-payment-service/
- group: commercial
  href: https://artifacts.apis.io/suomi-fi/plans/suomi-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suomi-fi-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/suomi-fi/authentication/suomi-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suomi-fi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/suomi-fi/security/suomi-fi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/suomi-fi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/suomi-fi/security/suomi-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suomi-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kehittajille.suomi.fi
- group: docs
  title: ''
  type: APIReference
  url: https://docs.palvelutietovaranto.suomi.fi/api-documentation/v12/
- group: docs
  title: ''
  type: Documentation
  url: https://kehittajille.suomi.fi/etusivu
- group: company
  title: ''
  type: Blog
  url: https://kehittajille.suomi.fi/ajankohtaista
- group: start
  title: Finnish Service Catalogue (PTV) API v12 - technical documentation for the implementer (API key, versions, environments)
  type: GettingStarted
  url: https://kehittajille.suomi.fi/services/servicecatalogue/utilisation-of-fsc-data-and-integrations/technical-documentation-for-the-implementer-of-the-integration-api-version-12
- group: start
  title: Deployment of Suomi.fi e-Authorizations
  type: GettingStarted
  url: https://kehittajille.suomi.fi/services/e-authorizations/deployment
- group: start
  title: Deployment of the Suomi.fi Data Exchange Layer
  type: GettingStarted
  url: https://kehittajille.suomi.fi/services/data-exchange-layer/deployment
- group: build
  title: Suomi.fi e-Authorizations (Valtuudet) Web API Node.js client (README calls it a test client)
  type: SDKs
  url: https://github.com/vrk-kpa/roles-auths-web-api-node-client
- group: operate
  title: Finnish Service Catalogue (PTV) user support - ptv-tuki@dvv.fi, including the IN and OUT interfaces
  type: Support
  url: https://kehittajille.suomi.fi/services/servicecatalogue/what-is-suomi-fi-finnish-service-catalogue/user-support
- group: operate
  title: Suomi.fi e-Authorizations - deployment support and customer service for organisations
  type: Support
  url: https://kehittajille.suomi.fi/services/e-authorizations/contact-us
- group: operate
  title: Suomi.fi Data Exchange Layer - general and technical support
  type: Support
  url: https://kehittajille.suomi.fi/services/data-exchange-layer/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vrk-kpa
- group: start
  title: ''
  type: Login
  url: https://palveluhallinta.suomi.fi/
- group: start
  title: Data Exchange Layer catalogue
  type: Portal
  url: https://liityntakatalogi.suomi.fi/
created: '2026-11-10'
description: Suomi.fi is the Finnish public sector's shared digital services platform, run by the Digital and Population Data Services Agency (Digi- ja väestötietovirasto, DVV). Its developer site (Suomi.fi kehittäjille) documents shared services such as Suomi.fi identification (tunnistus), e-authorizations (valtuudet), messages (viestit), payments (maksut), maps (kartat), the Data Exchange Layer (palveluväylä, X-Road), open data (avoindata) and the Finnish Service Catalogue (palvelutietovaranto, PTV), whose version 12 REST API is published with an OpenAPI 3.1.1 document.
image: https://kehittajille.suomi.fi/style-guide/img/kehittajille_meta_fi.png
json_schemas:
- name: ChannelResponse
  property_count: 0
  slug: suomi-fi-channel-response
- name: ConnectionResponse
  property_count: 10
  slug: suomi-fi-connection-response
- name: GeneralDescriptionResponse
  property_count: 0
  slug: suomi-fi-general-description-response
- name: OrganizationResponse
  property_count: 0
  slug: suomi-fi-organization-response
- name: ServiceCollectionResponse
  property_count: 6
  slug: suomi-fi-service-collection-response
- name: ServiceResponse
  property_count: 0
  slug: suomi-fi-service-response
jsonld:
- class_count: 120
  name: Suomi Fi Context
  property_count: 107
  slug: suomi-fi-context
layout: provider
modified: '2026-11-11'
name: Suomi.fi
nav: Providers
network: true
overview: 'Suomi.fi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Connection API, Countries API, General description API, and 15 more. Tagged areas include Government, Finland, Public Sector, Digital Identity, and Service Catalogue.


  The Suomi.fi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Suomi.fi''s developer surface includes pricing, authentication, API reference, documentation, engineering blog, getting-started guide, support, and 30 more developer resources.'
plans:
- name: Suomi.fi Plans Pricing
  plan_count: 10
  slug: suomi-fi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Suomi.fi Rate Limits
  slug: suomi-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Suomi.fi API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: suomi-fi-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    base: 55.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 62.8
    discoverability: 76.8
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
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
  name: Suomi.fi Authentication
  slug: suomi-fi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Suomi.fi Domain Security
  slug: suomi-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Suomi.fi Vulnerability Disclosure
  slug: suomi-fi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: suomi-fi
tags:
- Government
- Finland
- Public Sector
- Digital Identity
- Service Catalogue
- Open Data
- X-Road
website: https://kehittajille.suomi.fi
---
