---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: France Identité Agentic Access
  operation_count: 70
  slug: france-identite-agentic-access
  summary_line: 70 operations · 29 acting
api_count: 4
apis:
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: The Card Studio design of an attestation you issue, which test wallets draw as its card.
  name: France Identité Card designs API
  slug: france-identite-card-designs-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Whether an access or registration certificate is still valid.
  name: France Identité Certificate status API
  slug: france-identite-certificate-status-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: The registration certificates an intermediary attaches to its requests. Poll them; they change when a client changes what it asks for.
  name: France Identité Certificates to attach API
  slug: france-identite-certificates-to-attach-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Ask whether a request matches what a relying party registered. Public; the answer is signed.
  name: France Identité Check an intended use API
  slug: france-identite-check-an-intended-use-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Who chose the intermediary, and for which services and intended uses.
  name: France Identité Clients API
  slug: france-identite-clients-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Prove you control a domain, for your access certificates to name it.
  name: France Identité Domains API
  slug: france-identite-domains-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Services that issue attestations to wallets, and the attestations each one declares.
  name: France Identité Issuance services API
  slug: france-identite-issuance-services-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: What verifies the signatures above.
  name: France Identité Keys and certificates API
  slug: france-identite-keys-and-certificates-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Create, update and withdraw registrations. A partner manages its own organisation, with an API key or its partner space session; the sandbox registrar manages any.
  name: France Identité Manage registrations API
  slug: france-identite-manage-registrations-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Your organisation's registration, and changes to its name, prepared as a draft and then published.
  name: France Identité Organisation API
  slug: france-identite-organisation-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: The rules and formats behind the publications.
  name: France Identité Policies and schemas API
  slug: france-identite-policies-and-schemas-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: The requests an intermediary prepares for its clients. They are public, versioned, and copied by a client into its own intended use.
  name: France Identité Prepared requests API
  slug: france-identite-prepared-requests-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Data an issuer protects. An intended use that asks for it waits for the issuer's approval.
  name: France Identité Protected data API
  slug: france-identite-protected-data-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Find registered wallet-relying parties and their services. Public; every answer is signed.
  name: France Identité Read registrations API
  slug: france-identite-read-registrations-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: An intermediary registers a service that only queries wallets for others; a client registers a service an intermediary presents.
  name: France Identité Registration API
  slug: france-identite-registration-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: For monitoring.
  name: France Identité Service health API
  slug: france-identite-service-health-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: For any service of yours, verification or issuance. Suspend, resume or withdraw it, and renew or fetch its access certificate.
  name: France Identité Service lifecycle API
  slug: france-identite-service-lifecycle-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: The complete signed publications, for bootstrap, audit, and wallets that load lists of trusted entities.
  name: France Identité Trusted lists API
  slug: france-identite-trusted-lists-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Services that query wallets for your organisation, and the intended uses each one declares.
  name: France Identité Verification services API
  slug: france-identite-verification-services-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Signed, cacheable answers for one wallet decision. Use these first.
  name: France Identité Wallet lookups API
  slug: france-identite-wallet-lookups-api
- baseURL: https://api.playground.france-identite.gouv.fr/france-titres/registry
  baseurl_source: declared
  description: Which organisation your API key or session acts for.
  name: France Identité Credential API
  slug: france-identite-credential-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/france-identite/capabilities/france-identite-capability-edges.yml
  title: France Identité Business Capability Map
  type: CapabilityMap
  url: capabilities/france-identite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/france-identite/agentic-access/france-identite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/france-identite-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/france-identite/rate-limits/france-identite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/france-identite-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/france-identite/rules/france-identite-rules.yml
  title: ''
  type: Spectral
  url: rules/france-identite-rules.yml
- group: design
  href: https://artifacts.apis.io/france-identite/json-ld/france-identite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/france-identite-context.jsonld
- group: design
  href: https://artifacts.apis.io/france-identite/vocabulary/france-identite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/france-identite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/france-identite/data-model/france-identite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/france-identite-data-model.yml
- group: operate
  href: https://artifacts.apis.io/france-identite/changelog/france-identite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/france-identite-changelog.yml
- group: design
  href: https://artifacts.apis.io/france-identite/conventions/france-identite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/france-identite-conventions.yml
- group: start
  href: https://artifacts.apis.io/france-identite/sandbox/france-identite-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/france-identite-sandbox.yml
- group: design
  href: https://artifacts.apis.io/france-identite/errors/france-identite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/france-identite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/france-identite/conformance/france-identite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/france-identite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/france-identite/well-known/france-identite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/france-identite-well-known.yml
- group: other
  href: https://artifacts.apis.io/france-identite/hosts/france-identite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/france-identite-hosts.yml
- group: other
  href: https://artifacts.apis.io/france-identite/vendors/france-identite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/france-identite-vendors.yml
- group: auth
  href: https://artifacts.apis.io/france-identite/authentication/france-identite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/france-identite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/france-identite/security/france-identite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/france-identite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://france-identite.gouv.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://playground.france-identite.gouv.fr/
- group: docs
  title: ''
  type: APIReference
  url: https://playground.france-identite.gouv.fr/registry/apis/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://france-identite.gouv.fr/espace-pro/
- group: start
  title: ''
  type: Sandbox
  url: https://france-identite.gouv.fr/playground/
- group: start
  title: ''
  type: GettingStarted
  url: https://playground.france-identite.gouv.fr/registry/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://playground.france-identite.gouv.fr/registry/changelog/
- group: operate
  title: ''
  type: Support
  url: https://aide.france-identite.gouv.fr/
- group: company
  title: ''
  type: Blog
  url: https://france-identite.gouv.fr/actualite/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://france-identite.gouv.fr/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://france-identite.gouv.fr/conditions-generales-utilisation
created: '2026-11-24'
description: 'France Identité is the French State''s digital identity wallet application, operated by France Titres (Agence nationale des titres sécurisés, ANTS) with the Ministries of the Interior, Justice and others. It lets holders of the electronic national identity card create a certified digital identity, authenticate online through FranceConnect, and generate identity attestations. For partners it runs an EUDI Wallet Playground (playground.france-identite.gouv.fr) and a sandbox partner register at api.playground.france-identite.gouv.fr that publishes four OpenAPI 3.1 contracts: a public wallet trust API, the EU wallet-relying-party registrar API (Regulation 2025/848), an organisation API and an intermediary API. The register is a test scheme and, by its own docs, not an official production service.'
image: https://france-identite.gouv.fr/assets/img/FIN-profile-picture.jpg
json_schemas:
- name: CardDesign
  property_count: 11
  slug: france-identite-card-design
- name: CompactJws
  property_count: 0
  slug: france-identite-compact-jws
- name: Credential
  property_count: 4
  slug: france-identite-credential
- name: DomainProof
  property_count: 11
  slug: france-identite-domain-proof
- name: IssuanceServiceRegistration
  property_count: 18
  slug: france-identite-issuance-service-registration
- name: OrganisationResponse
  property_count: 1
  slug: france-identite-organisation-response
- name: Organisation
  property_count: 10
  slug: france-identite-organisation
- name: Readiness
  property_count: 5
  slug: france-identite-readiness
- name: RegistrationCertificatePolicy
  property_count: 7
  slug: france-identite-registration-certificate-policy
- name: RegistrationCertificates
  property_count: 2
  slug: france-identite-registration-certificates
- name: RequestTemplateInput
  property_count: 4
  slug: france-identite-request-template-input
- name: RequestTemplate
  property_count: 7
  slug: france-identite-request-template
- name: SandboxPolicy
  property_count: 8
  slug: france-identite-sandbox-policy
- name: TrustAnchorManifest
  property_count: 17
  slug: france-identite-trust-anchor-manifest
- name: TrustedEntityListIndex
  property_count: 3
  slug: france-identite-trusted-entity-list-index
- name: VerificationServiceRegistration
  property_count: 15
  slug: france-identite-verification-service-registration
- name: WalletRelyingPartyIdentifier
  property_count: 2
  slug: france-identite-wallet-relying-party-identifier
jsonld:
- class_count: 64
  name: France Identite Context
  property_count: 188
  slug: france-identite-context
layout: provider
modified: '2026-11-24'
name: France Identité
nav: Providers
network: true
overview: 'France Identité publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Card designs API, Certificate status API, Certificates to attach API, and 18 more. Tagged areas include Company, Digital Identity, Government, EUDI Wallet, and Identity Verification.


  The France Identité catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  France Identité''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 21 more developer resources.'
plans:
- name: France Identité Plans Pricing
  plan_count: 0
  slug: france-identite-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: France Identité Rate Limits
  slug: france-identite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: France Identité API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 11
  slug: france-identite-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 13.3
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 58.1
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/france-identite/france-identite-2026-12-08T210707.png
security:
- kind: authentication
  name: France Identité Authentication
  slug: france-identite-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: France Identité Domain Security
  slug: france-identite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: france-identite
tags:
- Company
- Digital Identity
- Government
- EUDI Wallet
- Identity Verification
- OpenID4VP
- Trust Lists
- France
website: https://france-identite.gouv.fr/
---
