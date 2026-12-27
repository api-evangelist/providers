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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Abilities API from TextMaster — 1 operation(s) for abilities.
  name: TextMaster Abilities API
  phrasing_intents:
  - id: getV1ClientsAbilities
    intent: List abilities available to my account
    question: Which translation, copywriting and proofreading abilities are available to my account?
  phrasing_ops: 1
  slug: textmaster-abilities-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The API Templates API from TextMaster — 2 operation(s) for api templates.
  name: TextMaster API Templates API
  phrasing_intents:
  - id: getV1ClientsApiTemplates
    intent: List API templates
    question: Which API templates are available to my account?
  - id: getV1ClientsApiTemplatesFilter
    intent: Filter API templates
    question: Can I find API templates matching a selector?
  phrasing_ops: 2
  slug: textmaster-api-templates-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Authors API from TextMaster — 1 operation(s) for authors.
  name: TextMaster Authors API
  phrasing_intents:
  - id: getV1ClientsAuthors
    intent: List potential authors for a project
    question: Which translators are available for a French-to-English translation project?
  phrasing_ops: 1
  slug: textmaster-authors-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Categories API from TextMaster — 1 operation(s) for categories.
  name: TextMaster Categories API
  phrasing_intents:
  - id: getV1PublicCategories
    intent: List public content categories
    question: What categories are available for content creation?
  phrasing_ops: 1
  slug: textmaster-categories-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Countries API from TextMaster — 1 operation(s) for countries.
  name: TextMaster Countries API
  phrasing_intents:
  - id: getV1PublicCountries
    intent: List countries for a locale
    question: Which countries are available for a given locale?
  phrasing_ops: 1
  slug: textmaster-countries-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Documents API from TextMaster — 7 operation(s) for documents.
  name: TextMaster Documents API
  phrasing_intents:
  - id: getV1ClientsProjectsByProjectIdDocuments
    intent: List documents in a project
    question: What documents are in my project?
  - id: postV1ClientsProjectsByProjectIdDocuments
    intent: Create a document in a project
    question: How do I add a new document to a project?
  - id: getV1ClientsProjectsByProjectIdDocumentsFilter
    intent: Filter a project's documents by criteria
    question: Can I narrow a project's documents down with a JSON selector instead of listing them all?
  - id: getV1ClientsProjectsByProjectIdDocumentsByDocumentId
    intent: Get a document
    question: What are the details of one document?
  - id: putV1ClientsProjectsByProjectIdDocumentsByDocumentId
    intent: Update a document
    question: How do I edit an existing document?
  - id: deleteV1ClientsProjectsByProjectIdDocumentsByDocumentId
    intent: Delete a document
    question: How do I remove a document from a project?
  - id: putV1ClientsProjectsByProjectIdDocumentsByDocumentIdComplete
    intent: Mark a document complete
    question: How do I mark a document as complete?
  - id: postV1ClientsProjectsByProjectIdDocumentsByDocumentIdReviewUrl
    intent: Generate a review link for a document
    question: How do I give a collaborator a link to proofread one document?
  phrasing_ops: 10
  slug: textmaster-documents-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Expertises API from TextMaster — 3 operation(s) for expertises.
  name: TextMaster Expertises API
  phrasing_intents:
  - id: getV1PublicExpertises
    intent: List public expertises
    question: What professional and interest expertises are available?
  - id: getV1PublicExpertisesByExpertiseIdSubExpertises
    intent: List sub-expertises of an expertise
    question: What sub-expertises belong to a given expertise?
  - id: getV1PublicExpertisesByExpertiseIdSubExpertisesBySubExpertiseId
    intent: Get one sub-expertise
    question: How do I look up a single sub-expertise by ID?
  phrasing_ops: 3
  slug: textmaster-expertises-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Glossaries API from TextMaster — 1 operation(s) for glossaries.
  name: TextMaster Glossaries API
  phrasing_intents:
  - id: getV1ClientsGlossaries
    intent: List glossaries
    question: Which glossaries do I have access to?
  phrasing_ops: 1
  slug: textmaster-glossaries-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Invoices API from TextMaster — 1 operation(s) for invoices.
  name: TextMaster Invoices API
  phrasing_intents:
  - id: getV1ClientsInvoices
    intent: List my invoices
    question: What invoices have I sent to my clients?
  phrasing_ops: 1
  slug: textmaster-invoices-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Languages API from TextMaster — 1 operation(s) for languages.
  name: TextMaster Languages API
  phrasing_intents:
  - id: getV1PublicLanguages
    intent: List supported languages
    question: Which languages does TextMaster support for translation?
  phrasing_ops: 1
  slug: textmaster-languages-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Locales API from TextMaster — 1 operation(s) for locales.
  name: TextMaster Locales API
  phrasing_intents:
  - id: getV1PublicLocales
    intent: List supported locales
    question: Which locales can I use for translation?
  phrasing_ops: 1
  slug: textmaster-locales-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The My Authors API from TextMaster — 3 operation(s) for my authors.
  name: TextMaster My Authors API
  phrasing_intents:
  - id: getV1ClientsMyAuthors
    intent: List authors in my TextMaster authors list
    question: Which of my authors are preferred and which are blacklisted?
  - id: postV1ClientsMyAuthors
    intent: Add an author to my authors
    question: How do I add an author to my authors list?
  - id: getV1ClientsMyAuthorsByAuthorId
    intent: Get one of my authors
    question: What details are stored for a specific author on my authors list?
  - id: putV1ClientsMyAuthorsByAuthorId
    intent: Update an author on my authors list
    question: How do I edit an author already on my authors list?
  - id: getV1ClientsProjectsByProjectIdMyAuthors
    intent: List authors who can do a project
    question: Which authors on my authors list are qualified to work on a project?
  phrasing_ops: 5
  slug: textmaster-my-authors-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Negotiated Contracts API from TextMaster — 1 operation(s) for negotiated contracts.
  name: TextMaster Negotiated Contracts API
  phrasing_intents:
  - id: getV1ClientsNegotiatedContracts
    intent: List negotiated contracts
    question: Which negotiated contracts have I signed?
  phrasing_ops: 1
  slug: textmaster-negotiated-contracts-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Projects API from TextMaster — 14 operation(s) for projects.
  name: TextMaster Projects API
  phrasing_intents:
  - id: getV1ClientsProjects
    intent: List my translation projects
    question: Which translation projects do I have open?
  - id: postV1ClientsProjects
    intent: Create a translation project
    question: How do I create a new translation project?
  - id: getV1ClientsProjectsFilter
    intent: Filter my translation projects
    question: Can I filter my projects by status?
  - id: getV1ClientsProjectsQuotation
    intent: Get a quote for a translation project
    question: How much will a translation project cost?
  - id: getV1ClientsProjectsByProjectId
    intent: Get one translation project
    question: What are the details of a specific project?
  - id: putV1ClientsProjectsByProjectId
    intent: Update a translation project
    question: Can I change the details of an existing project?
  - id: putV1ClientsProjectsByProjectIdActivateTmOptions
    intent: Activate translation memory on a project
    question: Can I turn on translation memory for an existing project?
  - id: putV1ClientsProjectsByProjectIdArchive
    intent: Archive a translation project
    question: How do I archive a project I'm done with?
  phrasing_ops: 16
  slug: textmaster-projects-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Receipts API from TextMaster — 1 operation(s) for receipts.
  name: TextMaster Receipts API
  phrasing_intents:
  - id: getV1ClientsReceipts
    intent: List receipts
    question: Which receipts have I received?
  phrasing_ops: 1
  slug: textmaster-receipts-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Support Messages API from TextMaster — 1 operation(s) for support messages.
  name: TextMaster Support Messages API
  phrasing_intents:
  - id: getV1ClientsProjectsByProjectIdDocumentsByDocumentIdSupportMessages
    intent: List a document's support messages
    question: What messages have been exchanged on a document in a project?
  - id: postV1ClientsProjectsByProjectIdDocumentsByDocumentIdSupportMessages
    intent: Send a support message on a document
    question: How do I ask the editor a question about a document?
  phrasing_ops: 2
  slug: textmaster-support-messages-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Transactions API from TextMaster — 1 operation(s) for transactions.
  name: TextMaster Transactions API
  phrasing_intents:
  - id: getV1ClientsTransactions
    intent: List my account transactions
    question: What transactions have been charged against my account?
  phrasing_ops: 1
  slug: textmaster-transactions-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The UploadProperties API from TextMaster — 1 operation(s) for uploadproperties.
  name: TextMaster Upload Properties API
  phrasing_intents:
  - id: postV1ClientsUploadProperties
    intent: Get upload properties for a file
    question: What upload properties do I need before uploading a file?
  phrasing_ops: 1
  slug: textmaster-uploadproperties-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Users API from TextMaster — 2 operation(s) for users.
  name: TextMaster Users API
  phrasing_intents:
  - id: getV1ClientsUsersMe
    intent: Get my own user information
    question: What user account is my API key signed in as?
  - id: putV1ClientsUsersByUserId
    intent: Update my user callback information
    question: How do I change the callback URL on my own user account?
  phrasing_ops: 2
  slug: textmaster-users-api
- baseURL: https://api.textmaster.com
  baseurl_source: declared
  description: The Work Templates API from TextMaster — 2 operation(s) for work templates.
  name: TextMaster Work Templates API
  phrasing_intents:
  - id: getV1ClientsWorkTemplates
    intent: List my work templates
    question: What work templates have I saved for my clients?
  - id: getV1ClientsWorkTemplatesByWorkTemplateName
    intent: Retrieve a work template
    question: How do I fetch the settings of one work template?
  phrasing_ops: 2
  slug: textmaster-work-templates-api
artifact_total: 33
asyncapis:
- description: ''
  name: Textmaster Event Surface
  slug: textmaster-event-surface
common:
- group: operate
  href: https://artifacts.apis.io/textmaster/rate-limits/textmaster-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/textmaster-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/textmaster/mcp/textmaster-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/textmaster-mcp.yml
- group: other
  href: https://artifacts.apis.io/textmaster/overlays/textmaster-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/textmaster-api-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.textmaster.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.textmaster.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.textmaster.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.textmaster.com/reference/abilities
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.textmaster.com/quick-start
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.textmaster.com/client
- group: operate
  title: ''
  type: Support
  url: mailto:support@textmaster.com
- group: start
  title: ''
  type: SignUp
  url: https://app.textmaster.com/sign_up
- group: start
  title: ''
  type: Login
  url: https://app.textmaster.com/sign_in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/textmaster
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acolad.com/en/legal-notices/website-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.textmaster.com/
- group: design
  href: https://artifacts.apis.io/textmaster/lifecycle/textmaster-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/textmaster-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/textmaster/bugbounty/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/textmaster/security/textmaster-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/textmaster-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/textmaster/security/textmaster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textmaster-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.textmaster.com/client/policies/subprocessors
- group: design
  href: https://artifacts.apis.io/textmaster/conformance/textmaster-conformance.yml
  title: ''
  type: Conformance
  url: conformance/textmaster-conformance.yml
- group: build
  href: https://artifacts.apis.io/textmaster/packages/textmaster-packages.yml
  title: ''
  type: Packages
  url: packages/textmaster-packages.yml
- group: build
  href: https://artifacts.apis.io/textmaster/packages/textmaster-packages.yml
  title: ''
  type: SDKs
  url: packages/textmaster-packages.yml
- group: agent
  href: https://artifacts.apis.io/textmaster/llms/textmaster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/textmaster-llms.txt
- group: other
  title: ''
  type: ContentSignal
  url: https://developer.textmaster.com/robots.txt
- group: agent
  href: https://artifacts.apis.io/textmaster/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/textmaster/plans/textmaster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/textmaster-plans-pricing.yml
- group: build
  title: ''
  type: Integrations
  url: https://docs.textmaster.com/client/integrations/pre-built-integrations
created: '2026-08-17'
description: TextMaster is a French professional translation, proofreading and copywriting platform that sells human-and-machine language work as an API-first service in 50+ languages. Clients create Projects, attach Documents (plain text or file URLs), request a quotation, launch against a prepaid credit wallet, and receive finished content back through status-change webhooks. The platform exposes a documented OpenAPI 3.0.3 REST API at api.textmaster.com covering projects, documents, glossaries, expertises, preferred authors, work/API templates, transactions, invoices and receipts, secured by OAuth 2.0 authorization-code apps with 22 granular scopes plus a legacy signature strategy. It ships first-party Akeneo, Magento 2, Salesforce Commerce Cloud and Hybris connectors and a PHP API client. TextMaster is now part of Acolad Group; the marketing site is a transition landing page pointing at Acolad's Lia platform, while the application, the API and the developer portal remain live and in service.
finops:
- has_sources: true
  method: derived
  name: TextMaster Finops
  primary_unit: ''
  service_category: ''
  slug: textmaster-finops
  template: true
image: https://www.textmaster.com/assets/textmaster-logo.svg
layout: provider
modified: '2026-08-17'
name: TextMaster
nav: Providers
network: true
overview: 'TextMaster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Abilities API, API Templates API, Authors API, and 17 more. Tagged areas include Company, Translation, Localization, Language Services, and Copywriting.


  The TextMaster catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TextMaster''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, and 23 more developer resources.'
plans:
- name: TextMaster Plans Pricing
  plan_count: 0
  slug: textmaster-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: TextMaster Rate Limits
  slug: textmaster-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TextMaster API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 6
    warn: 8
  slug: textmaster-rules
scopes:
- name: TextMaster Scopes
  scope_count: 22
  slug: textmaster-scopes
  summary_line: 22 scopes · authorizationCode
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.65
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 53.2
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 39.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/textmaster/textmaster-2026-09-02T163300.png
security:
- kind: authentication
  name: TextMaster Authentication
  slug: textmaster-authentication
  summary_line: oauth2/custom-signature · 2 schemes
- kind: domain-security
  name: TextMaster Domain Security
  slug: textmaster-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TextMaster Vulnerability Disclosure
  slug: textmaster-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: Authenticate against the TextMaster API
  slug: textmaster-authenticate-oauth-app
  url: https://artifacts.apis.io/textmaster/skills/textmaster-authenticate-oauth-app.md
- name: Collect completed translations and reconcile spend
  slug: textmaster-collect-completed-translations
  url: https://artifacts.apis.io/textmaster/skills/textmaster-collect-completed-translations.md
- name: Quote and order a translation project
  slug: textmaster-quote-and-order-translation
  url: https://artifacts.apis.io/textmaster/skills/textmaster-quote-and-order-translation.md
- name: Subscribe to TextMaster project and document events
  slug: textmaster-subscribe-to-project-events
  url: https://artifacts.apis.io/textmaster/skills/textmaster-subscribe-to-project-events.md
slug: textmaster
tags:
- Company
- Translation
- Localization
- Language Services
- Copywriting
- Proofreading
- Machine Translation
- Content Production
- Translation Memory
- Glossary
- Ecommerce Localization
- Product Information Management
- Webhook
- OAuth
- Software-as-a-Service
- Authentication
website: https://www.textmaster.com/
---
