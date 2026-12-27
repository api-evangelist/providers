---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Address validation and normalisation against the French Service National de l'Adresse reference base. Autocompletes and corrects addresses as they are typed in signup forms, checkout flows and CRM rec
  name: La Poste ControlAdresse v2
  slug: la-poste-controladresse-v2
- description: Forward geocoding over the La Poste address base - resolve a known postal address to the GPS coordinates La Poste holds for it, for mapping, routing and territory analysis.
  name: La Poste Geolocalisation v1
  slug: la-poste-geolocalisation-v1
- description: Reverse geocoding - given a latitude/longitude pair, returns between one and five nearby French postal addresses within a predefined radius.
  name: La Poste Geolocalisation inversee v1
  slug: la-poste-geolocalisation-inversee-v1
- description: 'Booking API for "Passer mon code avec La Poste" - the official La Poste driving-theory examination service. Covers session lookup, candidate validation, pre-reservations and reservations for both the '
  name: Code de la route v2
  slug: code-de-la-route-v2
- description: Colissimo's SOAP web services for e-commerce shipping - shipping-label and return-label generation, pickup planning, deposit-slip (bordereau) generation, international product lookup, and pickup-point
  name: Colissimo Web Services
  slug: colissimo-web-services
- baseURL: https://data.laposte.fr/data-fair/api/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Administration API from La Poste Groupe — 3 operation(s) for administration.
  name: La Poste Groupe Administration API
  phrasing_intents:
  - id: ping
    intent: Check the service health
    question: Is the service up and running?
  - id: getApiDoc
    intent: Get the OpenAPI documentation
    question: Where can I download the OpenAPI v3 document for this service?
  - id: getVocabulary
    intent: List the data concepts
    question: Which concepts can I use to annotate data on this service?
  phrasing_ops: 3
  slug: la-poste-groupe-administration-api
- baseURL: https://data.laposte.fr/data-fair/api/v1
  baseurl_source: contract
  conformant_ops: 0
  description: The Applications API from La Poste Groupe — 2 operation(s) for applications.
  name: La Poste Groupe Applications API
  phrasing_intents:
  - id: listApplications
    intent: Lister les applications publiées
    question: Quelles applications ont été publiées sur le data fair ?
  - id: postApplication
    intent: Créer une application
    question: Comment créer une nouvelle application pour publier un jeu de données ?
  - id: getApplication
    intent: Lire une application
    question: Quelles informations sont stockées pour une application, comme sa description et ses publications ?
  - id: putApplication
    intent: Créer ou remplacer une application
    question: Comment remplacer une application entière en spécifiant son identifiant ?
  - id: patchApplication
    intent: Modifier une application
    question: Comment changer seulement le titre ou la description d'une application ?
  - id: deleteApplication
    intent: Supprimer une application
    question: Comment supprimer une application publiée ?
  phrasing_ops: 6
  slug: la-poste-groupe-applications-api
- baseURL: https://api.laposte.fr/suivi/v2
  baseurl_source: declared
  description: The Digiposte API from La Poste Groupe — 5 operation(s) for digiposte.
  name: La Poste Groupe Digiposte API
  phrasing_intents:
  - id: DéposerUnDocumentCertifié
    intent: Certify and deposit a document
    question: How do I deposit a certified document into Digiposte +?
  - id: CréerUneAdhésion
    intent: Créer une adhésion à un flux documentaire
    question: Comment inscrire un abonné à un nouveau flux documentaire Digiposte ?
  - id: RésilierUneAdhésion
    intent: Rescind a document subscription
    question: How do I end an abonné's subscription to a document flow?
  - id: RécupérerLaListeDesAdhésionsExistantes
    intent: Lister les adhésions en cours
    question: Quelles adhésions à des flux documentaires sont en cours ?
  - id: ObtenirUnToken«Client_credentials»
    intent: Obtenir un token d'accès client Digiposte
    question: Comment obtenir un token d'accès client pour déposer des documents sans abonné connecté ?
  phrasing_ops: 5
  slug: la-poste-groupe-digiposte-api
- baseURL: https://data.laposte.fr/data-fair/api/v1
  baseurl_source: contract
  description: The JDD / Éditable API from La Poste Groupe — 10 operation(s) for jdd / éditable.
  name: La Poste Groupe JDD / Éditable API
  phrasing_intents:
  - id: createLine
    intent: Add a row to an editable dataset
    question: How do I add a new row to an editable dataset?
  - id: deleteAllLines
    intent: Delete all lines from a dataset
    question: How do I clear every row out of an editable dataset?
  - id: readRevisions
    intent: List a dataset's line revisions
    question: What changes have been made to the lines of a dataset over time?
  - id: readLineRevisions
    intent: List a row's revisions
    question: Which changes were made to a specific row over time?
  - id: readLine
    intent: Get a line from a dataset
    question: What does a specific row in an editable dataset contain?
  - id: updateLine
    intent: Replace a line in a dataset
    question: How do I overwrite a row's content entirely in an editable dataset?
  - id: patchLine
    intent: Edit a line in a dataset
    question: How do I change just the name of a row in an editable dataset?
  - id: deleteLine
    intent: Delete a line from a dataset
    question: How do I remove a single row from an editable dataset?
  phrasing_ops: 18
  slug: la-poste-groupe-jdd-ditable-api
- baseURL: https://data.laposte.fr/data-fair/api/v1
  baseurl_source: contract
  description: The JDD / Données API from La Poste Groupe — 18 operation(s) for jdd / données.
  name: La Poste Groupe JDD / Données API
  phrasing_intents:
  - id: writeData
    intent: Update a dataset's data
    question: How do I upload a new version of a dataset's file?
  - id: readLines
    intent: Read a dataset's rows
    question: How do I fetch the rows of a dataset?
  - id: getValues
    intent: List distinct values of a column
    question: What are the unique values in a dataset column?
  - id: getValuesLabels
    intent: List column values with labels
    question: How do I get the labels for each value in a select column?
  - id: getValuesAgg
    intent: Aggregate values by column
    question: How do I count how many rows fall into each value of a column?
  - id: getMetricAgg
    intent: Calculate a metric on a column
    question: What is the average of a column in a dataset?
  - id: getSimpleMetricsAgg
    intent: Calculate standard metrics on columns
    question: What are the standard statistics for a dataset's columns?
  - id: getWordsAgg
    intent: List significant words in a column
    question: Which words are most significant in a text column?
  phrasing_ops: 19
  slug: la-poste-groupe-jdd-donn-es-api
- baseURL: https://data.laposte.fr/data-fair/api/v1
  baseurl_source: contract
  description: The JDD / Métadonnées API from La Poste Groupe — 12 operation(s) for jdd / métadonnées.
  name: La Poste Groupe JDD / Métadonnées API
  phrasing_intents:
  - id: putDataset
    intent: Create or replace a dataset
    question: How do I create a new dataset with its own slug and title?
  - id: readDescription
    intent: Get a dataset's metadata
    question: What title, summary and license does a dataset have?
  - id: writeDescription
    intent: Update a dataset's metadata
    question: How do I change a dataset's summary or license?
  - id: delete
    intent: Delete a dataset
    question: How do I delete a dataset I no longer publish?
  - id: readSchema
    intent: Get a dataset's column schema
    question: What columns does a dataset have and what are their types?
  - id: readSafeSchema
    intent: Read a dataset's reduced column schema
    question: Which column names and types does a dataset have, without its enum values?
  - id: readApiDoc
    intent: Get a dataset's public OpenAPI doc
    question: Where is the public OpenAPI documentation for a dataset?
  - id: readPrivateApiDoc
    intent: Get a dataset's private OpenAPI doc
    question: Can I access the private OpenAPI documentation of a dataset?
  phrasing_ops: 17
  slug: la-poste-groupe-jdd-m-tadonn-es-api
- baseURL: https://data.laposte.fr/data-fair/api/v1
  baseurl_source: contract
  conformant_ops: 0
  description: The Jeux de données (JDD) API from La Poste Groupe — 1 operation(s) for jeux de données (jdd).
  name: La Poste Groupe Jeux de données (JDD) API
  phrasing_intents:
  - id: listDatasets
    intent: List jeux de données
    question: Quels jeux de données ai-je accès ?
  - id: postDataset
    intent: Créer un jeu de données
    question: Comment créer un jeu de données avec un schéma de colonnes ?
  phrasing_ops: 2
  slug: la-poste-groupe-jeux-de-donn-es-jdd-api
- baseURL: https://api-order-lh-pro-ct-sacc.paas-01.build.net.intra.laposte.fr
  baseurl_source: contract
  description: The LH PRO resources API from La Poste Groupe — 2 operation(s) for lh pro resources.
  name: La Poste Groupe LH PRO resources API
  phrasing_intents:
  - id: postOrder
    intent: Create a LH PRO mailing order
    question: How do I submit a batch of registered mail items as one LH PRO order?
  - id: postPDDNGGenerationRequest
    intent: Request proof of deposit for LH PRO orders
    question: How do I get proof of deposit for a batch of LH PRO orders?
  phrasing_ops: 2
  slug: la-poste-groupe-lh-pro-resources-api
- baseURL: https://api.laposte.fr/suivi/v2
  baseurl_source: declared
  description: The Partner API from La Poste Groupe — 4 operation(s) for partner.
  name: La Poste Groupe Partner API
  phrasing_intents:
  - id: QualifierUneDémarche
    intent: Qualify a partner procedure
    question: How do I approve a partner's digital procedure?
  - id: RécupérerUnDocumentD'uneDémarche
    intent: Get one document from a partner procedure
    question: How do I download a single document from a partner's procedure?
  - id: RécupérerTousLesDocumentsD'uneDémarcheDansUnFichierZip
    intent: Download all documents of a partner procedure as ZIP
    question: Can I download every document in a partner procedure as one ZIP file?
  - id: RécupérerLesDémarchesD'unPartenaire
    intent: List a partner's procedures
    question: Which procedures has a partner submitted?
  phrasing_ops: 4
  slug: la-poste-groupe-partner-api
- baseURL: https://api.laposte.fr/suivi/v2
  baseurl_source: declared
  description: The Resend Purl API from La Poste Groupe — 1 operation(s) for resend purl.
  name: La Poste Groupe Resend Purl API
  phrasing_intents:
  - id: RenvoyerLeLienDePersonnalisationÀUnUtilisateur
    intent: Resend the personalization link to a user
    question: How do I resend the Digiposte personalization link to a user who lost it?
  phrasing_ops: 1
  slug: la-poste-groupe-resend-purl-api
- baseURL: https://api.laposte.fr/suivi/v2
  baseurl_source: declared
  description: Everything about one to 10 trackings with or without account's link
  name: La Poste Groupe Suivi API
  phrasing_intents:
  - id: '1.0'
    intent: Get tracking information for a shipment
    question: How do I track a package by its tracking number?
  - id: '1.1'
    intent: Check CORS preflight for tracking
    question: What does a browser preflight request for tracking look like?
  phrasing_ops: 2
  slug: la-poste-groupe-suivi-api
- baseURL: https://api.laposte.fr/suivi/v2
  baseurl_source: declared
  description: The User API from La Poste Groupe — 2 operation(s) for user.
  name: La Poste Groupe User API
  phrasing_intents:
  - id: CréerOuRenouvelerL'urlDePersonnalisationD'unComptePartiel
    intent: Renew a partial account customization URL
    question: How can I get a new customization link for a partial account whose link has expired?
  - id: CréerUnNouveauComptePartiel
    intent: Create a new partial Digiposte + account
    question: How do I create a partial Digiposte + account for a user?
  phrasing_ops: 2
  slug: la-poste-groupe-user-api
artifact_total: 28
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.lapostegroupe.com/en/news/ces-2019-jaab
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/capabilities/la-poste-groupe-capability-edges.yml
  title: La Poste Groupe Business Capability Map
  type: CapabilityMap
  url: capabilities/la-poste-groupe-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/overlays/la-poste-groupe-suivi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/la-poste-groupe-suivi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/overlays/la-poste-groupe-digiposte-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/la-poste-groupe-digiposte-overlay.yaml
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/overlays/la-poste-groupe-lettre-recommandee-en-ligne-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/la-poste-groupe-lettre-recommandee-en-ligne-overlay.yaml
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/overlays/la-poste-groupe-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/la-poste-groupe-open-data-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/la-poste-groupe/security/la-poste-groupe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/la-poste-groupe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/la-poste-groupe/security/la-poste-groupe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-poste-groupe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/la-poste-groupe/scopes/la-poste-groupe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/la-poste-groupe-scopes.yml
- group: auth
  href: https://artifacts.apis.io/la-poste-groupe/authentication/la-poste-groupe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/la-poste-groupe-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.lapostegroupe.com/fr
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.laposte.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation-okapi.laposte.fr/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.laposte.fr/catalog-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.laposte.fr/getting-started
- group: operate
  title: ''
  type: Support
  url: https://faq.developer.laposte.fr
- group: company
  title: ''
  type: Blog
  url: https://www.lapostegroupe.com/fr/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeveloperLaPoste
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.laposte.fr/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.laposte.fr/data-privacy
- group: build
  title: ''
  type: Postman
  url: https://github.com/DeveloperLaPoste/okapi-postman
- group: build
  href: https://artifacts.apis.io/la-poste-groupe/packages/la-poste-groupe-packages.yml
  title: ''
  type: Packages
  url: packages/la-poste-groupe-packages.yml
- group: build
  href: https://artifacts.apis.io/la-poste-groupe/packages/la-poste-groupe-packages.yml
  title: ''
  type: SDKs
  url: packages/la-poste-groupe-packages.yml
- group: build
  href: https://artifacts.apis.io/la-poste-groupe/cli/la-poste-groupe-cli.yml
  title: ''
  type: CLI
  url: cli/la-poste-groupe-cli.yml
- group: agent
  href: https://artifacts.apis.io/la-poste-groupe/well-known/la-poste-groupe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/la-poste-groupe-well-known.yml
- group: auth
  href: https://artifacts.apis.io/la-poste-groupe/well-known/la-poste-groupe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/la-poste-groupe-security.txt
- group: auth
  href: https://artifacts.apis.io/la-poste-groupe/security/la-poste-groupe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/la-poste-groupe-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/la-poste-groupe/conventions/la-poste-groupe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/la-poste-groupe-conventions.yml
- group: design
  href: https://artifacts.apis.io/la-poste-groupe/errors/la-poste-groupe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/la-poste-groupe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/la-poste-groupe/lifecycle/la-poste-groupe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/la-poste-groupe-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.laposte.fr/status/api
- group: design
  href: https://artifacts.apis.io/la-poste-groupe/conformance/la-poste-groupe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/la-poste-groupe-conformance.yml
- group: start
  href: https://artifacts.apis.io/la-poste-groupe/sandbox/la-poste-groupe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/la-poste-groupe-sandbox.yml
- group: design
  href: https://artifacts.apis.io/la-poste-groupe/data-model/la-poste-groupe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/la-poste-groupe-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/la-poste-groupe/plans/la-poste-groupe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/la-poste-groupe-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/la-poste-groupe/plans/la-poste-groupe-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/la-poste-groupe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/la-poste-groupe/rate-limits/la-poste-groupe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/la-poste-groupe-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/la-poste-groupe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/la-poste-groupe/llms/la-poste-groupe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-poste-groupe-llms.txt
- group: commercial
  href: https://artifacts.apis.io/la-poste-groupe/terms/la-poste-groupe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/la-poste-groupe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/privacy/la-poste-groupe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/la-poste-groupe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/la-poste-groupe/eligibility/la-poste-groupe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/la-poste-groupe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/la-poste-groupe/ai-preferences/la-poste-groupe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/la-poste-groupe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/la-poste-groupe/data-license/la-poste-groupe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/la-poste-groupe-data-license.yml
created: '2026-09-02'
description: 'La Poste Groupe is the French state-owned postal, parcel, banking and digital services group. Its public API programme runs on Okapi, the group''s own API management platform, published at developer.laposte.fr: nine APIs covering shipment tracking across mail, Colissimo and Chronopost (Suivi v2), address validation and normalisation (ControlAdresse v2), forward and reverse geocoding, the Digiposte certified digital-safe partner API, online registered mail (Lettre recommandee en ligne), driving-licence exam booking (Code de la route) and an Open Data gateway over data.laposte.fr. Colissimo, the group''s parcel arm, additionally publishes SOAP contracts for label generation and pickup-point lookup at ws.colissimo.fr, and GeoPost/DPDgroup sits inside the same group. Access is metered by subscription plans with published quotas and prices, and calls are authenticated with an X-Okapi-Key header against the api.laposte.fr gateway.'
finops:
- has_sources: true
  method: derived
  name: La Poste Groupe Finops
  primary_unit: ''
  service_category: ''
  slug: la-poste-groupe-finops
  template: true
image: https://developer.laposte.fr/apple-touch-icon.png
layout: provider
modified: '2026-09-02'
name: La Poste Groupe
nav: Providers
network: true
overview: 'La Poste Groupe publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Administration API, Applications API, Digiposte API, and 14 more. Tagged areas include Company, Logistics, Shipping, Package Tracking, and Postal.


  The La Poste Groupe catalog on APIs.io includes 1 Spectral governance ruleset.


  La Poste Groupe''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, CLI, and 37 more developer resources.'
plans:
- name: La Poste Groupe Plans Pricing
  plan_count: 10
  slug: la-poste-groupe-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: La Poste Groupe Rate Limits
  slug: la-poste-groupe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: La Poste Groupe API Rules
  rule_count: 63
  severity_counts:
    error: 40
    hint: 0
    info: 7
    warn: 16
  slug: la-poste-groupe-rules
scopes:
- name: La Poste Groupe Scopes
  scope_count: 0
  slug: la-poste-groupe-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.04
      facet: regulatory
      mean: 13.3
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.78
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 80.8
    discoverability: 80.4
    operational_transparency: 57.1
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
  previous_composite: 63.8
  provenance:
    conformance: derived
    contracts:
      callable: 58.3
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/la-poste-groupe/la-poste-groupe-2026-10-11T110315.png
security:
- kind: authentication
  name: La Poste Groupe Authentication
  slug: la-poste-groupe-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: La Poste Groupe Domain Security
  slug: la-poste-groupe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: La Poste Groupe Vulnerability Disclosure
  slug: la-poste-groupe-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: la-poste-deposit-a-certified-document
  slug: la-poste-groupe-deposit-a-certified-document
  url: https://artifacts.apis.io/la-poste-groupe/skills/la-poste-groupe-deposit-a-certified-document.md
- name: la-poste-query-postal-open-data
  slug: la-poste-groupe-query-postal-open-data
  url: https://artifacts.apis.io/la-poste-groupe/skills/la-poste-groupe-query-postal-open-data.md
- name: la-poste-track-a-shipment
  slug: la-poste-groupe-track-a-shipment
  url: https://artifacts.apis.io/la-poste-groupe/skills/la-poste-groupe-track-a-shipment.md
slug: la-poste-groupe
tags:
- Company
- Logistics
- Shipping
- Package Tracking
- Postal
- Addresses
- Geocoding
- Open Data
- Document Management
- Identity
- Government
- France
website: https://www.lapostegroupe.com/fr
---
