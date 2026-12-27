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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 0
  name: VNG Realisatie Agentic Access
  operation_count: 245
  slug: vng-realisatie-agentic-access
  summary_line: 245 operations · 143 acting
api_count: 10
apis:
- baseURL: /api/v1
  baseurl_source: spec
  description: Een API om een autorisatiecomponent (AC) te benaderen.
  name: VNG Realisatie Autorisaties API
  slug: vng-realisatie-autorisaties-api
- baseURL: /api/v1
  baseurl_source: spec
  description: Een API om een besluitregistratiecomponent (BRC) te benaderen.
  name: VNG Realisatie Besluiten API
  slug: vng-realisatie-besluiten-api
- baseURL: https://catalogi-api.vng.cloud/api/v1
  baseurl_source: declared
  description: Een API om een zaaktypecatalogus (ZTC) te benaderen.
  name: VNG Realisatie Catalogi API
  slug: vng-realisatie-catalogi-api
- baseURL: https://documenten-api.vng.cloud/api/v1
  baseurl_source: declared
  description: Een API om een documentregistratiecomponent (DRC) te benaderen.
  name: VNG Realisatie Documenten API
  slug: vng-realisatie-documenten-api
- baseURL: https://virtserver.swaggerhub.com/VNGRealisatie/api/klantinteracties/v00
  baseurl_source: spec
  description: Een API om een klantinteractiecomponent (KIC) te benaderen.
  name: VNG Realisatie Klantinteracties
  slug: vng-realisatie-klantinteracties-api
- baseURL: /api/v1
  baseurl_source: spec
  description: 'The API consists of three parts:'
  name: VNG Realisatie Notification API
  slug: vng-realisatie-notificaties-api
- baseURL: http://referentielijsten-api.internal/api/v1
  baseurl_source: spec
  description: Een API om referentielijstwaarden en de gemeentelijke selectielijst tebenaderen.
  name: VNG Realisatie Referentielijsten & Selectielijst API
  slug: vng-realisatie-referentielijsten-api
- baseURL: https://virtserver.swaggerhub.com/VNGRealisatie/api/bg_imwoz_woz/v1
  baseurl_source: spec
  description: The BG IMWOZ WOZ from VNG Realisatie.
  name: VNG Realisatie BG IMWOZ WOZ
  slug: vng-realisatie-woz-bevragen-api
- baseURL: https://zaken-api.vng.cloud/api/v1/
  baseurl_source: declared
  description: Een API om een zaakregistratiecomponent (ZRC) te benaderen.
  name: VNG Realisatie Zaken API
  slug: vng-realisatie-zaken-api
artifact_total: 115
common:
- group: other
  href: https://artifacts.apis.io/vng-realisatie/capabilities/vng-realisatie-capability-edges.yml
  title: VNG Realisatie Business Capability Map
  type: CapabilityMap
  url: capabilities/vng-realisatie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vng-realisatie/agentic-access/vng-realisatie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vng-realisatie-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/rules/vng-realisatie-rules.yml
  title: ''
  type: Spectral
  url: rules/vng-realisatie-rules.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/rules/vng-realisatie-haal-centraal-common-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vng-realisatie-haal-centraal-common-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/json-ld/vng-realisatie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vng-realisatie-context.jsonld
- group: design
  href: https://artifacts.apis.io/vng-realisatie/vocabulary/vng-realisatie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vng-realisatie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vng-realisatie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/data-model/vng-realisatie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vng-realisatie-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vng-realisatie/changelog/vng-realisatie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vng-realisatie-changelog.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/conventions/vng-realisatie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vng-realisatie-conventions.yml
- group: start
  href: https://artifacts.apis.io/vng-realisatie/sandbox/vng-realisatie-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vng-realisatie-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.informatiebeveiligingsdienst.nl/responsible-disclosure-english/
- group: auth
  href: https://artifacts.apis.io/vng-realisatie/scopes/vng-realisatie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vng-realisatie-scopes.yml
- group: operate
  href: https://artifacts.apis.io/vng-realisatie/lifecycle/vng-realisatie-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vng-realisatie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/lifecycle/vng-realisatie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vng-realisatie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/errors/vng-realisatie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vng-realisatie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vng-realisatie/conformance/vng-realisatie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vng-realisatie-conformance.yml
- group: other
  href: https://artifacts.apis.io/vng-realisatie/overlays/vng-realisatie-autorisaties-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vng-realisatie-autorisaties-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/vng-realisatie/well-known/vng-realisatie-vng-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vng-realisatie-vng-security.txt
- group: agent
  href: https://artifacts.apis.io/vng-realisatie/well-known/vng-realisatie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vng-realisatie-well-known.yml
- group: other
  href: https://artifacts.apis.io/vng-realisatie/hosts/vng-realisatie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vng-realisatie-hosts.yml
- group: other
  href: https://artifacts.apis.io/vng-realisatie/vendors/vng-realisatie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vng-realisatie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vng-realisatie/authentication/vng-realisatie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vng-realisatie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vng-realisatie/security/vng-realisatie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vng-realisatie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vng-realisatie/security/vng-realisatie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vng-realisatie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standaarden.vng.nl/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/VNG-Realisatie/Haal-Centraal-common/blob/48fe071b9e2ece2900b7e84dd9f2d6ec5da87a6c/.spectral.yml
- group: docs
  title: ''
  type: Documentation
  url: https://standaarden.vng.nl/API-standaarden
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VNG-Realisatie
- group: company
  title: ''
  type: About
  url: https://vng.nl/artikelen/vng-realisatie
- group: operate
  title: ''
  type: Support
  url: https://vng.nl/contact
- group: company
  title: ''
  type: Blog
  url: https://vng.nl/nieuws
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vng.nl/privacyverklaring-vereniging-van-nederlandse-gemeenten
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://vng.nl/toegankelijkheid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vng
- group: other
  href: https://artifacts.apis.io/vng-realisatie/privacy/vng-realisatie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vng-realisatie-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vng-realisatie/GEMMA-kenniswerkplek
created: '2026-10-09'
description: VNG Realisatie is the implementation organisation of the Vereniging van Nederlandse Gemeenten (VNG, the Association of Netherlands Municipalities). It supports municipal development, delivery and enforcement (merged with VNG Naleving on 1 January 2023), and publishes the municipal API standards, information models and StUF standards catalogued at standaarden.vng.nl — including Haal Centraal, ZGW (gemma-zaken) and Klantinteracties APIs built on the Dutch REST API Design Rules — with source, specifications and Spectral rulesets maintained in the VNG-Realisatie GitHub organization.
image: https://avatars.githubusercontent.com/u/34739001?s=280&v=4
json_schemas:
- name: Applicatie
  property_count: 5
  slug: vng-realisatie-applicatie
- name: AuditTrail
  property_count: 16
  slug: vng-realisatie-audit-trail
- name: BesluitInformatieObject
  property_count: 3
  slug: vng-realisatie-besluit-informatie-object
- name: Besluit
  property_count: 15
  slug: vng-realisatie-besluit
- name: BesluitTypeCreate
  property_count: 20
  slug: vng-realisatie-besluit-type-create
- name: BesluitType
  property_count: 20
  slug: vng-realisatie-besluit-type
- name: BesluitTypeUpdate
  property_count: 20
  slug: vng-realisatie-besluit-type-update
- name: BestandsDeelRequest
  property_count: 2
  slug: vng-realisatie-bestands-deel-request
- name: BestandsDeelResponse
  property_count: 6
  slug: vng-realisatie-bestands-deel-response
- name: Catalogus
  property_count: 12
  slug: vng-realisatie-catalogus
- name: CorrigeerInterneTaak_parameters
  property_count: 5
  slug: vng-realisatie-corrigeer-interne-taak-parameters
- name: DigitaalAdres
  property_count: 6
  slug: vng-realisatie-digitaal-adres
- name: Domain
  property_count: 5
  slug: vng-realisatie-domain
- name: Eigenschap
  property_count: 13
  slug: vng-realisatie-eigenschap
- name: EnkelvoudigInformatieObjectCreateLockRequest
  property_count: 23
  slug: vng-realisatie-enkelvoudig-informatie-object-create-lock-request
- name: EnkelvoudigInformatieObjectWithLockRequest
  property_count: 24
  slug: vng-realisatie-enkelvoudig-informatie-object-with-lock-request
- name: EnkelvoudigInformatieObjectWithLock
  property_count: 28
  slug: vng-realisatie-enkelvoudig-informatie-object-with-lock
- name: Event
  property_count: 16
  slug: vng-realisatie-event
- name: GeautomatiseerdeActor
  property_count: 6
  slug: vng-realisatie-geautomatiseerde-actor
- name: GebruiksrechtenRequest
  property_count: 4
  slug: vng-realisatie-gebruiksrechten-request
- name: Gebruiksrechten
  property_count: 5
  slug: vng-realisatie-gebruiksrechten
- name: Health
  property_count: 2
  slug: vng-realisatie-health
- name: InformatieObjectType
  property_count: 14
  slug: vng-realisatie-informatie-object-type
- name: InterneTaak
  property_count: 7
  slug: vng-realisatie-interne-taak
- name: Klantcontact
  property_count: 11
  slug: vng-realisatie-klantcontact
- name: Land
  property_count: 4
  slug: vng-realisatie-land
- name: MarkeerInterneTaakVerwerkt_parameters
  property_count: 1
  slug: vng-realisatie-markeer-interne-taak-verwerkt-parameters
- name: Medewerker
  property_count: 9
  slug: vng-realisatie-medewerker
- name: ObjectInformatieObjectRequest
  property_count: 3
  slug: vng-realisatie-object-informatie-object-request
- name: ObjectInformatieObject
  property_count: 4
  slug: vng-realisatie-object-informatie-object
- name: ObjectVanKlantcontact
  property_count: 12
  slug: vng-realisatie-object-van-klantcontact
- name: OrganisatorischeEenheid
  property_count: 10
  slug: vng-realisatie-organisatorische-eenheid
- name: PaginatedCatalogusList
  property_count: 4
  slug: vng-realisatie-paginated-catalogus-list
- name: PaginatedEigenschapList
  property_count: 4
  slug: vng-realisatie-paginated-eigenschap-list
- name: PaginatedRolTypeList
  property_count: 4
  slug: vng-realisatie-paginated-rol-type-list
- name: PaginatedStatusList
  property_count: 4
  slug: vng-realisatie-paginated-status-list
- name: PaginatedStatusTypeList
  property_count: 4
  slug: vng-realisatie-paginated-status-type-list
- name: PaginatedZaakObjectTypeList
  property_count: 4
  slug: vng-realisatie-paginated-zaak-object-type-list
- name: PaginatedZaakTypeInformatieObjectTypeList
  property_count: 4
  slug: vng-realisatie-paginated-zaak-type-informatie-object-type-list
- name: PatchedEigenschap
  property_count: 13
  slug: vng-realisatie-patched-eigenschap
- name: PatchedEnkelvoudigInformatieObjectWithLockRequest
  property_count: 24
  slug: vng-realisatie-patched-enkelvoudig-informatie-object-with-lock-request
- name: PatchedGebruiksrechtenRequest
  property_count: 4
  slug: vng-realisatie-patched-gebruiksrechten-request
- name: PatchedRolType
  property_count: 10
  slug: vng-realisatie-patched-rol-type
- name: PatchedStatusType
  property_count: 19
  slug: vng-realisatie-patched-status-type
- name: PatchedZaakInformatieObject
  property_count: 10
  slug: vng-realisatie-patched-zaak-informatie-object
- name: PatchedZaakObject
  property_count: 9
  slug: vng-realisatie-patched-zaak-object
- name: PatchedZaakObjectType
  property_count: 13
  slug: vng-realisatie-patched-zaak-object-type
- name: PatchedZaak
  property_count: 41
  slug: vng-realisatie-patched-zaak
- name: PatchedZaakTypeInformatieObjectType
  property_count: 8
  slug: vng-realisatie-patched-zaak-type-informatie-object-type
- name: ProcesType
  property_count: 7
  slug: vng-realisatie-proces-type
- name: RegistreerGeautomatiseerdeActor_parameters
  property_count: 3
  slug: vng-realisatie-registreer-geautomatiseerde-actor-parameters
- name: RegistreerInterneTaak_parameters
  property_count: 4
  slug: vng-realisatie-registreer-interne-taak-parameters
- name: RegistreerMedewerker_parameters
  property_count: 6
  slug: vng-realisatie-registreer-medewerker-parameters
- name: Registreerklantcontact_parameters
  property_count: 9
  slug: vng-realisatie-registreerklantcontact-parameters
- name: Resultaat
  property_count: 29
  slug: vng-realisatie-resultaat
- name: ResultaatTypeCreate
  property_count: 24
  slug: vng-realisatie-resultaat-type-create
- name: ResultaatType
  property_count: 24
  slug: vng-realisatie-resultaat-type
- name: ResultaatTypeUpdate
  property_count: 24
  slug: vng-realisatie-resultaat-type-update
- name: ResultaattypeOmschrijvingGeneriek
  property_count: 4
  slug: vng-realisatie-resultaattype-omschrijving-generiek
- name: Resultaten
  property_count: 4
  slug: vng-realisatie-resultaten
- name: Rol
  property_count: 14
  slug: vng-realisatie-rol
- name: RolType
  property_count: 10
  slug: vng-realisatie-rol-type
- name: SchemaEIO
  property_count: 28
  slug: vng-realisatie-schema-eio
- name: SluimerendWOZObjectHalCollectie
  property_count: 2
  slug: vng-realisatie-sluimerend-wozobject-hal-collectie
- name: SluimerendWOZObjectHal
  property_count: 13
  slug: vng-realisatie-sluimerend-wozobject-hal
- name: Status
  property_count: 9
  slug: vng-realisatie-status
- name: StatusType
  property_count: 19
  slug: vng-realisatie-status-type
- name: Subscription
  property_count: 12
  slug: vng-realisatie-subscription
- name: Verzending
  property_count: 16
  slug: vng-realisatie-verzending
- name: WaterschapHalCollectie
  property_count: 2
  slug: vng-realisatie-waterschap-hal-collectie
- name: WaterschapHal
  property_count: 4
  slug: vng-realisatie-waterschap-hal
- name: WijzigGeautomatiseerdeActor_parameters
  property_count: 4
  slug: vng-realisatie-wijzig-geautomatiseerde-actor-parameters
- name: WijzigMedewerker_parameters
  property_count: 7
  slug: vng-realisatie-wijzig-medewerker-parameters
- name: WOZObjectHalCollectie
  property_count: 2
  slug: vng-realisatie-wozobject-hal-collectie
- name: WOZObjectHal
  property_count: 48
  slug: vng-realisatie-wozobject-hal
- name: ZaakContactMoment
  property_count: 4
  slug: vng-realisatie-zaak-contact-moment
- name: ZaakInformatieObject
  property_count: 10
  slug: vng-realisatie-zaak-informatie-object
- name: ZaakObject
  property_count: 9
  slug: vng-realisatie-zaak-object
- name: ZaakObjectType
  property_count: 13
  slug: vng-realisatie-zaak-object-type
- name: Zaak
  property_count: 41
  slug: vng-realisatie-zaak
- name: ZaakTypeCreate
  property_count: 43
  slug: vng-realisatie-zaak-type-create
- name: ZaakTypeInformatieObjectType
  property_count: 8
  slug: vng-realisatie-zaak-type-informatie-object-type
- name: ZaakType
  property_count: 43
  slug: vng-realisatie-zaak-type
- name: ZaakTypeUpdate
  property_count: 43
  slug: vng-realisatie-zaak-type-update
- name: ZaakVerzoek
  property_count: 4
  slug: vng-realisatie-zaak-verzoek
- name: ZaakZoek
  property_count: 47
  slug: vng-realisatie-zaak-zoek
- name: ZoekGeautomatiseerdeActor_parameters
  property_count: 3
  slug: vng-realisatie-zoek-geautomatiseerde-actor-parameters
- name: ZoekInterneTaak_parameters
  property_count: 8
  slug: vng-realisatie-zoek-interne-taak-parameters
- name: ZoekMedewerker_parameters
  property_count: 3
  slug: vng-realisatie-zoek-medewerker-parameters
jsonld:
- class_count: 120
  name: Vng Realisatie Context
  property_count: 256
  slug: vng-realisatie-context
layout: provider
modified: '2026-10-09'
name: VNG Realisatie
nav: Providers
network: true
overview: 'VNG Realisatie publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Autorisaties API, Besluiten API, Catalogi API, and 6 more. Tagged areas include Company, Government, Municipalities, Netherlands, and API Standards.


  The VNG Realisatie catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VNG Realisatie''s developer surface includes changelog, sandbox, authentication, documentation, support, engineering blog, and 31 more developer resources.'
plans:
- name: VNG Realisatie Plans Pricing
  plan_count: 0
  slug: vng-realisatie-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: VNG Realisatie Rate Limits
  slug: vng-realisatie-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  - ./spectral_rules/allof-adds-property.yml
  - ./spectral_rules/allof-extends-object.yml
  - ./spectral_rules/allof-single-extension.yml
  - ./spectral_rules/enum-value-snake-case.yml
  - ./spectral_rules/query-parameter-names-camel-case.yml
  - ./spectral_rules/property-of-object-type.yml
  - ./spectral_rules/schema-names-pascal-case.yml
  - ./spectral_rules/too-much-information.yml
  name: VNG Realisatie — haal centraal common rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: vng-realisatie-haal-centraal-common-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: VNG Realisatie API Rules
  rule_count: 62
  severity_counts:
    error: 38
    hint: 0
    info: 9
    warn: 15
  slug: vng-realisatie-rules
scopes:
- name: VNG Realisatie Scopes
  scope_count: 34
  slug: vng-realisatie-scopes
  summary_line: 34 scopes
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 13.3
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 28.0
    contract_quality: 70.0
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 55.6
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vng-realisatie/vng-realisatie-2026-10-11T133103.png
security:
- kind: authentication
  name: VNG Realisatie Authentication
  slug: vng-realisatie-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VNG Realisatie Domain Security
  slug: vng-realisatie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VNG Realisatie Vulnerability Disclosure
  slug: vng-realisatie-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: look-up-a-woz-object
  slug: vng-realisatie-look-up-a-woz-object
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-look-up-a-woz-object.md
- name: publish-a-zaaktype
  slug: vng-realisatie-publish-a-zaaktype
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-publish-a-zaaktype.md
- name: record-a-besluit
  slug: vng-realisatie-record-a-besluit
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-record-a-besluit.md
- name: register-a-klantcontact
  slug: vng-realisatie-register-a-klantcontact
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-register-a-klantcontact.md
- name: register-a-zaak
  slug: vng-realisatie-register-a-zaak
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-register-a-zaak.md
- name: store-a-document
  slug: vng-realisatie-store-a-document
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-store-a-document.md
- name: subscribe-to-notifications
  slug: vng-realisatie-subscribe-to-notifications
  url: https://artifacts.apis.io/vng-realisatie/skills/vng-realisatie-subscribe-to-notifications.md
slug: vng-realisatie
tags:
- Company
- Government
- Municipalities
- Netherlands
- API Standards
- Common Ground
- Open Standard
- Public Sector
website: https://standaarden.vng.nl/
---
