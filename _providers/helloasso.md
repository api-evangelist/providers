---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: Helloasso Agentic Access
  operation_count: 152
  slug: helloasso-agentic-access
  summary_line: 152 operations · 77 acting
api_count: 8
apis:
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Annuaire API from Helloasso — 2 operation(s) for annuaire.
  name: Helloasso Annuaire API
  slug: helloasso-annuaire-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des articles en vente des évènements. Un article en vente est un produit ou un service proposé lors d'un évènement.
  name: Helloasso Articles en vente API
  slug: helloasso-articles-en-vente-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des boutiques des évènements. Une boutique est un lien où sont proposés des articles ou des services lors d'un évènement.
  name: Helloasso Boutiques API
  slug: helloasso-boutiques-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des catégories de billets des évènements. Une catégorie de billet est une famille de billet proposé pour un évènement.
  name: Helloasso Catégories de billets API
  slug: helloasso-cat-gories-de-billets-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Checkout API from Helloasso — 2 operation(s) for checkout.
  name: Helloasso Checkout API
  slug: helloasso-checkout-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des clients des organisations. Un client est une personne qui a acheté un billet ou qui s'est inscrite à un événement.
  name: Helloasso Clients API
  slug: helloasso-clients-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des codes promotionnels des évènements. Un code promotionnel est un code qui permet d'appliquer une réduction sur le prix d'un billet pour un évènement.
  name: Helloasso Codes promotionnels API
  slug: helloasso-codes-promotionnels-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Commandes API from Helloasso — 7 operation(s) for commandes.
  name: Helloasso Commandes API
  slug: helloasso-commandes-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des commandes et remboursements des évènements. Une commande ou un remboursement est un mouvement financier lié à un évènement.
  name: Helloasso Commandes et remboursements API
  slug: helloasso-commandes-et-remboursements-api
- baseURL: https://api.plusbilletterie.helloasso.com/v1
  baseurl_source: declared
  description: Simulate the verification of your organization.
  name: Helloasso Compliance API
  slug: helloasso-compliance-api
- baseURL: https://docs.helloasso.com/
  baseurl_source: declared
  description: The CustomFieldsAnswer API from Helloasso — 1 operation(s) for customfieldsanswer.
  name: Helloasso Custom Fields Answer API
  slug: helloasso-customfieldsanswer-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Forms API from Helloasso — 2 operation(s) for forms.
  name: Helloasso Forms API
  slug: helloasso-forms-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Formulaires API from Helloasso — 6 operation(s) for formulaires.
  name: Helloasso Formulaires API
  slug: helloasso-formulaires-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Liste de valeurs API from Helloasso — 3 operation(s) for liste de valeurs.
  name: Helloasso Liste de valeurs API
  slug: helloasso-liste-de-valeurs-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Organisation API from Helloasso — 1 operation(s) for organisation.
  name: Helloasso Organisation API
  slug: helloasso-organisation-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des organisations (structures) qui utilisent la plateforme pour vendre des billets et gérer leurs événements.
  name: Helloasso Organisations API
  slug: helloasso-organisations-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Configuration du mini-site public d’un organisateur.
  name: Helloasso Organizational broadcast API
  slug: helloasso-organizational-broadcast-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Pages personnalisées du mini-site public d’un organisateur.
  name: Helloasso Pages du broadcast API
  slug: helloasso-pages-du-broadcast-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Paiements API from Helloasso — 4 operation(s) for paiements.
  name: Helloasso Paiements API
  slug: helloasso-paiements-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Partenaires API from Helloasso — 5 operation(s) for partenaires.
  name: Helloasso Partenaires API
  slug: helloasso-partenaires-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des participants des évènements des organisations. Un participant est une personne qui assiste à un évènement ou qui a acheté un billet pour un évènement.
  name: Helloasso Participants API
  slug: helloasso-participants-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des produits des évènements. Un produit est un article ou un service proposé lors d'un évènement.
  name: Helloasso Produits API
  slug: helloasso-produits-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des réponses aux formulaires des évènements. Une réponse au formulaire est une réponse fournie par un participant à un formulaire lié à un évènement.
  name: Helloasso Réponses aux formulaires API
  slug: helloasso-r-ponses-aux-formulaires-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Tags API from Helloasso — 1 operation(s) for tags.
  name: Helloasso Tags API
  slug: helloasso-tags-api
- baseURL: https://api.plusbilletterie.helloasso.com/v1
  baseurl_source: declared
  description: Simulate Tap to Pay payments.
  name: Helloasso Tap To Pay API
  slug: helloasso-taptopay-api
- baseURL: https://api.helloasso.com/oauth2
  baseurl_source: declared
  description: The Token API from Helloasso — 1 operation(s) for token.
  name: Helloasso Token API
  slug: helloasso-token-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Utilisateurs API from Helloasso — 1 operation(s) for utilisateurs.
  name: Helloasso Utilisateurs API
  slug: helloasso-utilisateurs-api
- baseURL: https://api.plusbilletterie.helloasso.com
  baseurl_source: declared
  description: Gestion des évènements des organisations. Un évènement est une occasion pour laquelle des billets peuvent être vendus ou des inscriptions peuvent être faites.
  name: Helloasso Évènements API
  slug: helloasso-v-nements-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Values definitions API from Helloasso — 1 operation(s) for values definitions.
  name: Helloasso Values definitions API
  slug: helloasso-values-definitions-api
- baseURL: https://api.helloasso.com/v5
  baseurl_source: declared
  description: The Versements API from Helloasso — 1 operation(s) for versements.
  name: Helloasso Versements API
  slug: helloasso-versements-api
artifact_total: 50
asyncapis:
- description: ''
  name: Helloasso Webhooks
  slug: helloasso-webhooks
common:
- group: other
  href: https://artifacts.apis.io/helloasso/capabilities/helloasso-capability-edges.yml
  title: Helloasso Business Capability Map
  type: CapabilityMap
  url: capabilities/helloasso-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/helloasso/agentic-access/helloasso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helloasso-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/helloasso/rules/helloasso-rules.yml
  title: ''
  type: Spectral
  url: rules/helloasso-rules.yml
- group: design
  href: https://artifacts.apis.io/helloasso/json-ld/helloasso-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helloasso-context.jsonld
- group: design
  href: https://artifacts.apis.io/helloasso/vocabulary/helloasso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helloasso-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helloasso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helloasso/asyncapi/helloasso-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/helloasso-webhooks.yml
- group: design
  href: https://artifacts.apis.io/helloasso/data-model/helloasso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helloasso-data-model.yml
- group: design
  href: https://artifacts.apis.io/helloasso/conventions/helloasso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/helloasso-conventions.yml
- group: start
  href: https://artifacts.apis.io/helloasso/sandbox/helloasso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/helloasso-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/helloasso/authentication/helloasso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helloasso-authentication.yml
- group: design
  href: https://artifacts.apis.io/helloasso/errors/helloasso-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helloasso-problem-types.yml
- group: design
  href: https://artifacts.apis.io/helloasso/conformance/helloasso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helloasso-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helloasso/llms/helloasso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helloasso-llms.txt
- group: agent
  href: https://artifacts.apis.io/helloasso/well-known/helloasso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helloasso-well-known.yml
- group: other
  href: https://artifacts.apis.io/helloasso/hosts/helloasso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helloasso-hosts.yml
- group: other
  href: https://artifacts.apis.io/helloasso/vendors/helloasso-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helloasso-vendors.yml
- group: build
  href: https://artifacts.apis.io/helloasso/packages/helloasso-packages.yml
  title: ''
  type: SDKs
  url: packages/helloasso-packages.yml
- group: build
  href: https://artifacts.apis.io/helloasso/packages/helloasso-packages.yml
  title: ''
  type: Packages
  url: packages/helloasso-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.helloasso.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HelloAsso
- group: auth
  href: https://artifacts.apis.io/helloasso/security/helloasso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloasso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helloasso.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.helloasso.com/politique-de-confidentialite
- group: company
  title: ''
  type: Blog
  url: https://www.helloasso.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.helloasso.com/centre-d-aide
- group: docs
  title: ''
  type: Documentation
  url: https://info.helloasso.com/solutions
- group: start
  title: ''
  type: DeveloperPortal
  url: https://info.helloasso.com
created: '2026-11-16'
description: HelloAsso is a French payment and fundraising platform dedicated to supporting associations and non‑profit organizations. It offers free tools for online donations, event ticketing, membership management, and crowdfunding, all financed by voluntary contributions from users. The service is regulated as a payment institution in France and operates under the ESUS and ORIAS certifications, ensuring compliance and transparency for the charitable sector.
json_schemas:
- name: eventCreate
  property_count: 41
  slug: helloasso-event-create
- name: event
  property_count: 45
  slug: helloasso-event
- name: eventUpdate
  property_count: 41
  slug: helloasso-event-update
- name: formCreate
  property_count: 6
  slug: helloasso-form-create
- name: form
  property_count: 10
  slug: helloasso-form
- name: formUpdate
  property_count: 6
  slug: helloasso-form-update
- name: HelloAsso.Api.V5.Common.Models.Directory.ListFormsRequest
  property_count: 29
  slug: helloasso-hello-asso-api-v5-common-models-directory-list-forms-request
- name: HelloAsso.Api.V5.Common.Models.Forms.FormPublicModel
  property_count: 29
  slug: helloasso-hello-asso-api-v5-common-models-forms-form-public-model
- name: HelloAsso.Api.V5.Common.Models.Forms.FormQuickCreateRequest
  property_count: 42
  slug: helloasso-hello-asso-api-v5-common-models-forms-form-quick-create-request
- name: HelloAsso.Api.V5.Common.Models.Organizations.OrganizationPublicModel
  property_count: 27
  slug: helloasso-hello-asso-api-v5-common-models-organizations-organization-public-model
- name: HelloAsso.Api.V5.Common.Models.Statistics.ItemDetail
  property_count: 22
  slug: helloasso-hello-asso-api-v5-common-models-statistics-item-detail
- name: HelloAsso.Api.V5.Common.Models.Statistics.PaymentDetail
  property_count: 21
  slug: helloasso-hello-asso-api-v5-common-models-statistics-payment-detail
jsonld:
- class_count: 120
  name: Helloasso Context
  property_count: 336
  slug: helloasso-context
layout: provider
modified: '2026-11-16'
name: Helloasso
nav: Providers
network: true
overview: 'Helloasso publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Annuaire API, Articles en vente API, Boutiques API, and 27 more. Tagged areas include Crowdfunding and E-Commerce.


  The Helloasso catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Helloasso''s developer surface includes sandbox, authentication, getting-started guide, engineering blog, support, documentation, and 22 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Helloasso API Rules
  rule_count: 49
  severity_counts:
    error: 27
    hint: 0
    info: 4
    warn: 18
  slug: helloasso-rules
scopes:
- name: Helloasso Scopes
  scope_count: 0
  slug: helloasso-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 58.7
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 13.3
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helloasso/helloasso-2026-12-08T214251.png
security:
- kind: authentication
  name: Helloasso Authentication
  slug: helloasso-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Helloasso Domain Security
  slug: helloasso-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: helloasso-verify-organization
  slug: helloasso-verify-organization
  url: https://artifacts.apis.io/helloasso/skills/helloasso-verify-organization.md
slug: helloasso
tags:
- Crowdfunding
- E-Commerce
website: https://helloasso.com/
---
