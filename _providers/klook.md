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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Klook Agentic Access
  operation_count: 12
  slug: klook-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://{supplier_endpoint}/octo
  baseurl_source: declared
  description: The Availability API from Klook — 2 operation(s) for availability.
  name: Klook Availability API
  slug: klook-availability-api
- baseURL: https://{supplier_endpoint}/octo
  baseurl_source: declared
  description: The Bookings API from Klook — 5 operation(s) for bookings.
  name: Klook Bookings API
  slug: klook-bookings-api
- baseURL: https://{supplier_endpoint}/octo
  baseurl_source: declared
  description: The Products API from Klook — 2 operation(s) for products.
  name: Klook Products API
  slug: klook-products-api
- baseURL: https://{supplier_endpoint}/octo
  baseurl_source: declared
  description: The Supplier API from Klook — 1 operation(s) for supplier.
  name: Klook Supplier API
  slug: klook-supplier-api
artifact_total: 16
asyncapis:
- description: ''
  name: Klook Notifications Webhooks
  slug: klook-notifications-webhooks
collections:
- collection_type: open
  name: OCTO API Specification Availability API
  slug: open-klook-availability-api
- collection_type: open
  name: OCTO API Specification Availability Bookings API
  slug: open-klook-bookings-api
- collection_type: open
  name: OCTO API Specification Availability Products API
  slug: open-klook-products-api
- collection_type: open
  name: OCTO API Specification Availability Supplier API
  slug: open-klook-supplier-api
common:
- group: agent
  href: https://artifacts.apis.io/klook/agentic-access/klook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/klook-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/klook/rules/klook-rules.yml
  title: ''
  type: Spectral
  url: rules/klook-rules.yml
- group: design
  href: https://artifacts.apis.io/klook/vocabulary/klook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klook-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/klook/lifecycle/klook-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/klook-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/klook/errors/klook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klook-problem-types.yml
- group: other
  href: https://artifacts.apis.io/klook/hosts/klook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klook-hosts.yml
- group: build
  href: https://artifacts.apis.io/klook/integrations/klook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/klook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/klook/vendors/klook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klook-vendors.yml
- group: other
  href: https://artifacts.apis.io/klook/capabilities/klook-capability-edges.yml
  title: Klook Business Capability Map
  type: CapabilityMap
  url: capabilities/klook-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.klook.com/en-US/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://klook.gitbook.io/openapi
- group: docs
  title: ''
  type: Documentation
  url: https://klook.gitbook.io/openapi
- group: docs
  title: ''
  type: APIReference
  url: https://klook.gitbook.io/openapi/getting-started/endpoint-and-capabilities.md
- group: start
  title: ''
  type: GettingStarted
  url: https://klook.gitbook.io/openapi/getting-started/integration-process.md
- group: company
  title: ''
  type: Partners
  url: https://www.klook.com/partner/
- group: other
  title: ''
  type: Affiliate
  url: https://affiliate.klook.com/home
- group: start
  title: ''
  type: MerchantPortal
  url: https://merchant.klook.com/
- group: start
  title: ''
  type: SignUp
  url: https://affiliate.klook.com/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klook.com/conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klook.com/en-US/policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.klook.com/en-US/cookiepolicy/
- group: operate
  title: ''
  type: Support
  url: https://www.klook.com/en-US/faq/
- group: company
  title: ''
  type: About
  url: https://www.klook.com/en-US/about/
- group: agent
  href: https://artifacts.apis.io/klook/llms/klook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klook-llms.txt
- group: auth
  href: https://artifacts.apis.io/klook/authentication/klook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klook-authentication.yml
- group: design
  href: https://artifacts.apis.io/klook/conventions/klook-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klook-conventions.yml
- group: design
  href: https://artifacts.apis.io/klook/errors/klook-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/klook-error-codes.yml
- group: design
  href: https://artifacts.apis.io/klook/conformance/klook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klook-conformance.yml
- group: design
  href: https://artifacts.apis.io/klook/lifecycle/klook-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klook-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/klook/changelog/klook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/klook-changelog.yml
- group: design
  href: https://artifacts.apis.io/klook/data-model/klook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klook-data-model.yml
- group: other
  href: https://artifacts.apis.io/klook/overlays/klook-octo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/klook-octo-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/klook/mcp/klook-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/klook-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/klook/asyncapi/klook-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/klook-notifications-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/klook/security/klook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klook-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/klook/terms/klook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klook/privacy/klook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klook/eligibility/klook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klook/ai-preferences/klook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klook/data-license/klook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klook-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: GitBook docs return HTML without a parsable OpenAPI spec.
  evidence:
  - status: 200
    url: https://klook.gitbook.io/openapi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Klook is a Hong Kong-headquartered travel and experiences booking platform for the "things to do" sector — attractions, tours and activities, theme parks, food and beverage, WiFi and SIM cards, and transportation passes. Klook publishes an Open API specification for merchants, suppliers, reservation systems and channel managers who want to distribute their inventory through Klook''s website, app and partner channels. The specification is an implementation of OCTO (Open Connectivity for Tours, Activities and Attractions), the open standard for the in-destination experiences industry: the supplier implements the OCTO core endpoints (Supplier, Products, Availability, Bookings) at their own host and Klook consumes them as the reseller, with optional Capabilities negotiated through the Octo-Capabilities header. Klook additionally runs an affiliate program and a merchant portal.'
image: https://res.klook.com/image/upload/klook_logo.png
layout: provider
modified: '2026-07-19'
name: Klook
nav: Providers
network: true
overview: 'Klook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Availability API, Bookings API, Products API, and 1 more. Tagged areas include Company, Marketplace, Travel, Tours and Activities, and Booking.


  The Klook catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Klook''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, changelog, and 34 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Klook API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: klook-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.08
  coverage:
    artifact_dirs: 37
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 57.4
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/klook/klook-2026-08-17T123946.png
security:
- kind: authentication
  name: Klook Authentication
  slug: klook-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Klook Domain Security
  slug: klook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cancel-or-amend-a-klook-booking
  slug: klook-cancel-and-amend-booking
  url: https://artifacts.apis.io/klook/skills/klook-cancel-and-amend-booking.md
- name: reserve-and-confirm-a-klook-booking
  slug: klook-reserve-and-confirm-booking
  url: https://artifacts.apis.io/klook/skills/klook-reserve-and-confirm-booking.md
- name: sync-a-klook-supplier-product-catalog-and-pricing
  slug: klook-sync-product-catalog
  url: https://artifacts.apis.io/klook/skills/klook-sync-product-catalog.md
slug: klook
tags:
- Company
- Marketplace
- Travel
- Tours and Activities
- Booking
- Experience
- Distribution
- OCTO
- Hospitality
website: https://www.klook.com/en-US/
---
