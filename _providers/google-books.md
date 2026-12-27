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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Google Books Agentic Access
  operation_count: 51
  slug: google-books-agentic-access
  summary_line: 51 operations · 21 acting
api_count: 13
apis:
- baseURL: https://www.googleapis.com/books/v1
  baseurl_source: declared
  description: The Volumes API from Google Books — 2 operation(s) for volumes.
  name: Google Books Volumes API
  slug: google-books-volumes-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Bookshelves API from Google Books — 3 operation(s) for bookshelves.
  name: Google Books Bookshelves API
  slug: google-books-bookshelves-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Cloudloading API from Google Books — 3 operation(s) for cloudloading.
  name: Google Books Cloudloading API
  slug: google-books-cloudloading-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Dictionary API from Google Books — 1 operation(s) for dictionary.
  name: Google Books Dictionary API
  slug: google-books-dictionary-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Familysharing API from Google Books — 3 operation(s) for familysharing.
  name: Google Books Familysharing API
  slug: google-books-familysharing-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Layers API from Google Books — 6 operation(s) for layers.
  name: Google Books Layers API
  slug: google-books-layers-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Myconfig API from Google Books — 5 operation(s) for myconfig.
  name: Google Books Myconfig API
  slug: google-books-myconfig-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Notification API from Google Books — 1 operation(s) for notification.
  name: Google Books Notification API
  slug: google-books-notification-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Onboarding API from Google Books — 2 operation(s) for onboarding.
  name: Google Books Onboarding API
  slug: google-books-onboarding-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Personalizedstream API from Google Books — 1 operation(s) for personalizedstream.
  name: Google Books Personalizedstream API
  slug: google-books-personalizedstream-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Promooffer API from Google Books — 3 operation(s) for promooffer.
  name: Google Books Promooffer API
  slug: google-books-promooffer-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Series API from Google Books — 2 operation(s) for series.
  name: Google Books Series API
  slug: google-books-series-api
- baseURL: https://books.googleapis.com
  baseurl_source: declared
  description: The Books Mylibrary API from Google Books — 12 operation(s) for books mylibrary.
  name: Google Books Books Mylibrary API
  slug: google-books-mylibrary-api
artifact_total: 30
collections:
- collection_type: open
  name: Google Books API
  slug: open-books
- collection_type: open
  name: Google Books Mylibrary API
  slug: open-google-books-mylibrary-api
- collection_type: open
  name: Google Books Mylibrary Users API
  slug: open-google-books-users-api
- collection_type: open
  name: Google Books Mylibrary Volumes API
  slug: open-google-books-volumes-api
common:
- group: other
  href: https://artifacts.apis.io/google-books/capabilities/google-books-capability-edges.yml
  title: Google Books Business Capability Map
  type: CapabilityMap
  url: capabilities/google-books-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-books/rules/google-books-rules.yml
  title: ''
  type: Spectral
  url: rules/google-books-rules.yml
- group: design
  href: https://artifacts.apis.io/google-books/rules/google-books-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-books-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-books/json-ld/google-books-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-books-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-books/vocabulary/google-books-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-books-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-books/data-model/google-books-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-books-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-books/conventions/google-books-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-books-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-books/lifecycle/google-books-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-books-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-books/errors/google-books-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-books-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-books/conformance/google-books-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-books-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-books/llms/google-books-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-books-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-books/well-known/google-books-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-books-security.txt
- group: agent
  href: https://artifacts.apis.io/google-books/well-known/google-books-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-books-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-books/hosts/google-books-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-books-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-books/integrations/google-books-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-books-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-books/packages/google-books-packages.yml
  title: ''
  type: SDKs
  url: packages/google-books-packages.yml
- group: build
  href: https://artifacts.apis.io/google-books/packages/google-books-packages.yml
  title: ''
  type: Packages
  url: packages/google-books-packages.yml
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794444122421735
- group: commercial
  href: https://artifacts.apis.io/google-books/plans/google-books-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-books-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-books/rate-limits/google-books-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-books-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-books/finops/google-books-finops.yml
  title: ''
  type: FinOps
  url: finops/google-books-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-books/agentic-access/google-books-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-books-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-books/security/google-books-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-books-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-books/security/google-books-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-books-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-books/authentication/google-books-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-books-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-books/scopes/google-books-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-books-scopes.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/books/docs/v1/getting_started
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/books/docs/v1/using
- group: design
  href: https://artifacts.apis.io/google-books/json-ld/books.jsonld
  title: ''
  type: JSONLD
  url: json-ld/books.jsonld
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/books/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/books/docs/v1/reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/books/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/books
created: '2026-03-13'
description: The Google Books API allows you to perform full-text searches and retrieve book information, viewability, and eBook availability. You can search for volumes, access detailed metadata including authors, publishers, and ISBNs, manage personal bookshelves, and determine content accessibility.
finops:
- has_sources: false
  method: generated
  name: Google Books Finops
  primary_unit: request
  service_category: API
  slug: google-books-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-books.png
json_schemas:
- name: Google Books Volume
  property_count: 7
  slug: books
jsonld:
- class_count: 21
  name: Books Context
  property_count: 1
  slug: books
- class_count: 38
  name: Google Books Context
  property_count: 105
  slug: google-books-context
layout: provider
modified: '2026-05-19'
name: Google Books
nav: Providers
network: true
overview: 'Google Books is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Volumes API, Bookshelves API, Cloudloading API, and 10 more. Tagged areas include Books, Ebooks, Google, Library, and Publishing.


  The Google Books catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Books'' developer surface includes support, sandbox, authentication, getting-started guide, pricing, documentation, API reference, and 31 more developer resources.'
plans:
- name: Google Books Plans Pricing
  plan_count: 3
  slug: google-books-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Google Books Rate Limits
  slug: google-books-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Books — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-books-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Books API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 9
  slug: google-books-rules
scopes:
- name: Google Books Scopes
  scope_count: 1
  slug: google-books-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 18.4
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.68
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.2
    catalog_earned_first_party: 0.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 62.8
    discoverability: 89.3
    operational_transparency: 16.7
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-books/google-books-2026-06-20T182027.png
security:
- kind: authentication
  name: Google Books Authentication
  slug: google-books-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Books Domain Security
  slug: google-books-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Books Vulnerability Disclosure
  slug: google-books-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-books
tags:
- Books
- Ebooks
- Google
- Library
- Publishing
- Reading
- Search
website: https://www.google.com/
---
