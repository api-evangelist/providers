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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 5
  name: X-Road (NIIS) Agentic Access
  operation_count: 263
  slug: x-road-global-agentic-access
  summary_line: 263 operations · 138 acting · 5 human-in-the-loop
api_count: 2
apis:
- description: SOAP management services of the X-Road central service (client registration, deletion, owner change, etc.).
  name: X-Road Management Services (SOAP)
  slug: management-services
- description: SOAP services for Security Server environmental monitoring and operational monitoring data (getSecurityServerOperationalData, health data).
  name: X-Road Environmental and Operational Monitoring (SOAP)
  slug: monitoring
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Backups and Backup Restoration
  name: X-Road (NIIS) Backups API
  slug: x-road-global-backups-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: CA endpoints
  name: X-Road (NIIS) Certificate Authorities API
  slug: x-road-global-certificate-authorities-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Certification Services
  name: X-Road (NIIS) Certification Services API
  slug: x-road-global-certification-services-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Clients (Members and Subsystems)
  name: X-Road (NIIS) Clients API
  slug: x-road-global-clients-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Configuration Parts
  name: X-Road (NIIS) Configuration Parts API
  slug: x-road-global-configuration-parts-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Configuration Source Anchors
  name: X-Road (NIIS) Configuration Source Anchors API
  slug: x-road-global-configuration-source-anchors-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: general resources related to Configuration Sources
  name: X-Road (NIIS) Configuration Sources API
  slug: x-road-global-configuration-sources-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: data space provisioning endpoints
  name: X-Road (NIIS) Dataspace API
  slug: x-road-global-dataspace-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: diagnostics endpoints
  name: X-Road (NIIS) Diagnostics API
  slug: x-road-global-diagnostics-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to approved DataSpace TLS certification authorities
  name: X-Road (NIIS) Ds Tls Certification Authorities API
  slug: x-road-global-ds-tls-certification-authorities-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Intermediate Certificate Authorities of approved DataSpace TLS certification authorities
  name: X-Road (NIIS) Ds Tls Intermediate Cas API
  slug: x-road-global-ds-tls-intermediate-cas-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: services' endpoints related endpoints
  name: X-Road (NIIS) Endpoints API
  slug: x-road-global-endpoints-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Global Groups
  name: X-Road (NIIS) Global Groups API
  slug: x-road-global-global-groups-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Central Server initialization
  name: X-Road (NIIS) Initialization API
  slug: x-road-global-initialization-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Intermediate Certificate Authorities
  name: X-Road (NIIS) Intermediate Cas API
  slug: x-road-global-intermediate-cas-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to the Issuer Service's shared host
  name: X-Road (NIIS) Issuer Service API
  slug: x-road-global-issuer-service-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: keys endpoints
  name: X-Road (NIIS) Keys API
  slug: x-road-global-keys-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: language endpoints
  name: X-Road (NIIS) Language API
  slug: x-road-global-language-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: local groups endpoints
  name: X-Road (NIIS) Local Groups API
  slug: x-road-global-local-groups-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: The mail API from X-Road (NIIS) — 2 operation(s) for mail.
  name: X-Road (NIIS) Mail API
  slug: x-road-global-mail-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to management requests
  name: X-Road (NIIS) Management Requests API
  slug: x-road-global-management-requests-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Management Services
  name: X-Road (NIIS) Management Services API
  slug: x-road-global-management-services-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Central Server's member classes
  name: X-Road (NIIS) Member Classes API
  slug: x-road-global-member-classes-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: member names endpoints
  name: X-Road (NIIS) Member Names API
  slug: x-road-global-member-names-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Members
  name: X-Road (NIIS) Members API
  slug: x-road-global-members-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to OCSP Responders
  name: X-Road (NIIS) Ocsp Responders API
  slug: x-road-global-ocsp-responders-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Security Servers
  name: X-Road (NIIS) Security Servers API
  slug: x-road-global-security-servers-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: service descriptions endpoints
  name: X-Road (NIIS) Service Descriptions API
  slug: x-road-global-service-descriptions-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: services endpoints
  name: X-Road (NIIS) Services API
  slug: x-road-global-services-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Global Configuration Signing Keys
  name: X-Road (NIIS) Signing Keys API
  slug: x-road-global-signing-keys-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Subsystems
  name: X-Road (NIIS) Subsystems API
  slug: x-road-global-subsystems-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to System info
  name: X-Road (NIIS) System API
  slug: x-road-global-system-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Central Server's Timestamping Services
  name: X-Road (NIIS) Timestamping Services API
  slug: x-road-global-timestamping-services-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: The token-certificates API from X-Road (NIIS) — 9 operation(s) for token-certificates.
  name: X-Road (NIIS) Token Certificates API
  slug: x-road-global-token-certificates-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Tokens
  name: X-Road (NIIS) Tokens API
  slug: x-road-global-tokens-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: resources related to Trusted Anchors
  name: X-Road (NIIS) Trusted Anchors API
  slug: x-road-global-trusted-anchors-api
- baseURL: https://{security-server-host}:4000/api/v1
  baseurl_source: declared
  description: x-road-instances endpoints
  name: X-Road (NIIS) X Road Instances API
  slug: x-road-global-x-road-instances-api
- baseURL: https://{central-server-host}
  baseurl_source: declared
  description: The Open API API from X-Road (NIIS) — 1 operation(s) for open api.
  name: X-Road (NIIS) Open API
  slug: x-road-global-open-api-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/x-road-global/capabilities/x-road-global-capability-edges.yml
  title: X-Road (NIIS) Business Capability Map
  type: CapabilityMap
  url: capabilities/x-road-global-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/x-road-global/agentic-access/x-road-global-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x-road-global-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/x-road-global/rules/x-road-global-rules.yml
  title: ''
  type: Spectral
  url: rules/x-road-global-rules.yml
- group: design
  href: https://artifacts.apis.io/x-road-global/json-ld/x-road-global-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/x-road-global-context.jsonld
- group: design
  href: https://artifacts.apis.io/x-road-global/vocabulary/x-road-global-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x-road-global-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/x-road-global/data-model/x-road-global-data-model.yml
  title: ''
  type: DataModel
  url: data-model/x-road-global-data-model.yml
- group: design
  href: https://artifacts.apis.io/x-road-global/errors/x-road-global-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x-road-global-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x-road-global/conformance/x-road-global-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x-road-global-conformance.yml
- group: other
  href: https://artifacts.apis.io/x-road-global/hosts/x-road-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x-road-global-hosts.yml
- group: other
  href: https://artifacts.apis.io/x-road-global/vendors/x-road-global-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x-road-global-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.x-road.global/terms_x-road_docs.html
- group: auth
  title: ''
  type: Security
  url: https://x-road.global/security
- group: auth
  href: https://artifacts.apis.io/x-road-global/authentication/x-road-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/x-road-global-authentication.yml
- group: auth
  href: https://artifacts.apis.io/x-road-global/security/x-road-global-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/x-road-global-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/x-road-global/security/x-road-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x-road-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x-road.global
- group: docs
  title: ''
  type: Documentation
  url: https://docs.x-road.global/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://x-road.global/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nordic-institute
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/nordic-institute/X-Road
- group: operate
  title: ''
  type: ChangeLog
  url: https://x-road.global/releases
created: '2026-11-10'
description: X-Road is open-source data exchange layer software maintained by the Nordic Institute for Interoperability Solutions (NIIS), used by governments (Estonia, Finland, Iceland and others) to build secure, federated information exchange ecosystems. Organisations run their own Security Servers and Central Servers; each ships a REST management API (Security Server Admin API, Central Server Admin API) plus SOAP management, monitoring and operational-monitoring services, all published as OpenAPI and WSDL in the nordic-institute/X-Road repository under the MIT license.
image: http://static1.squarespace.com/static/5a4f79d6aeb625d6f842c5d5/t/68f9ebdf485c9619c722cd2e/1761209311305/image2.jpg?format=1500w
json_schemas:
- name: ApprovedCertificationService
  property_count: 13
  slug: x-road-global-approved-certification-service
- name: ApprovedDsTlsCertificationAuthority
  property_count: 8
  slug: x-road-global-approved-ds-tls-certification-authority
- name: CertificateAuthority
  property_count: 13
  slug: x-road-global-certificate-authority
- name: CertificateDetails
  property_count: 18
  slug: x-road-global-certificate-details
- name: Client
  property_count: 13
  slug: x-road-global-client
- name: ConfigurationSigningKey
  property_count: 10
  slug: x-road-global-configuration-signing-key
- name: ManagementRequest
  property_count: 8
  slug: x-road-global-management-request
- name: Service
  property_count: 11
  slug: x-road-global-service
- name: TokenCertificate
  property_count: 11
  slug: x-road-global-token-certificate
- name: Token
  property_count: 12
  slug: x-road-global-token
jsonld:
- class_count: 120
  name: X Road Global Context
  property_count: 152
  slug: x-road-global-context
layout: provider
modified: '2026-11-10'
name: X-Road (NIIS)
nav: Providers
network: true
overview: 'X-Road (NIIS) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Backups API, Certificate Authorities API, Certification Services API, and 37 more. Tagged areas include Company, Government, Interoperability, Data Exchange, and Open Source.


  The X-Road (NIIS) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  X-Road (NIIS)''s developer surface includes authentication, documentation, changelog, and 18 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: X-Road (NIIS) API Rules
  rule_count: 68
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 16
  slug: x-road-global-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.76
      facet: regulatory
      mean: 13.3
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: X-Road (NIIS) Authentication
  slug: x-road-global-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: X-Road (NIIS) Domain Security
  slug: x-road-global-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: X-Road (NIIS) Vulnerability Disclosure
  slug: x-road-global-vulnerability-disclosure
  summary_line: no policy recorded
slug: x-road-global
tags:
- Company
- Government
- Interoperability
- Data Exchange
- Open Source
- Digital Public Infrastructure
- Security
website: https://x-road.global
---
