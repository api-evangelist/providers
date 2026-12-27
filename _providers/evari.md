---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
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
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Evari Agentic Access
  operation_count: 56
  slug: evari-agentic-access
  summary_line: 56 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.cloudstream.evari.tech/
  baseurl_source: declared
  description: The Evari Quotes microservice - the internal broker and underwriter quoting surface at /api/quotes/** plus a customer-facing mirror at /api/quotes/public/**. 49 paths, 56 operations and 70 definitions
  name: Evari Quotes API
  phrasing_intents:
  - id: HealthDiagnostics
    intent: Run a detailed system diagnostics check
    question: Can I get a full diagnostic report of the quotes service?
  - id: HealthHealthCheck
    intent: Check the quotes service is up
    question: Is the quotes service responding?
  - id: QuoteSearch
    intent: Search quotes by keyword
    question: How do I find quotes matching a keyword?
  - id: QuoteCount
    intent: Count quotes for a product
    question: How many quotes exist for a product?
  - id: QuoteGet
    intent: Get a quote
    question: How do I fetch one quote by id?
  - id: QuotePatch
    intent: Update a quote
    question: How do I change the customer or dates on a quote?
  - id: QuoteGetAll
    intent: List all quotes
    question: Can I list every quote in the system?
  - id: QuotePost
    intent: Create a quote
    question: How do I create a new quote for a customer?
  phrasing_ops: 56
  slug: evari-quotes-api
artifact_total: 16
collections:
- collection_type: open
  name: Evari Quotes API
  slug: open-evari-quotes-api
common:
- group: other
  href: https://artifacts.apis.io/evari/capabilities/evari-capability-edges.yml
  title: Evari Business Capability Map
  type: CapabilityMap
  url: capabilities/evari-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://evari.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://evari.tech/help-center/
- group: start
  title: ''
  type: GettingStarted
  url: https://evari.tech/help-center/categories/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://evari.tech/help-center/contact/
- group: company
  title: ''
  type: Blog
  url: https://evari.tech/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://evari.tech/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myevari
- group: commercial
  title: ''
  type: Pricing
  url: https://evari.tech/pricing
- group: commercial
  href: https://artifacts.apis.io/evari/plans/evari-plans.yml
  title: ''
  type: Plans
  url: plans/evari-plans.yml
- group: start
  title: ''
  type: SignUp
  url: https://quiva.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evari.tech/legal#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evari.tech/legal#privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://evari.tech/trust
- group: auth
  href: https://artifacts.apis.io/evari/security/evari-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/evari-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://evari.tech/trust
- group: auth
  title: ''
  type: Security
  url: https://evari.tech/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/evari/security/evari-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evari-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evari/well-known/evari-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evari-security.txt
- group: agent
  href: https://artifacts.apis.io/evari/well-known/evari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evari-well-known.yml
- group: auth
  href: https://artifacts.apis.io/evari/security/evari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evari-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/evari/openapi/evari-quotes-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/evari-quotes-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/evari/json-schema/evari-contracts-types.json
  title: ''
  type: JSONSchema
  url: json-schema/evari-contracts-types.json
- group: build
  href: https://artifacts.apis.io/evari/packages/evari-packages.yml
  title: ''
  type: Packages
  url: packages/evari-packages.yml
- group: auth
  href: https://artifacts.apis.io/evari/authentication/evari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evari-authentication.yml
- group: design
  href: https://artifacts.apis.io/evari/conventions/evari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evari-conventions.yml
- group: design
  href: https://artifacts.apis.io/evari/data-model/evari-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evari-data-model.yml
- group: design
  href: https://artifacts.apis.io/evari/conformance/evari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evari-conformance.yml
- group: design
  href: https://artifacts.apis.io/evari/lifecycle/evari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evari-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/evari/agentic-access/evari-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evari-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/evari/mcp/evari-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/evari-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evari/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/evari/llms/evari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evari-llms.txt
- group: other
  href: https://artifacts.apis.io/evari/overlays/evari-quotes-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evari-quotes-api-overlay.yaml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evari/
- group: commercial
  href: https://artifacts.apis.io/evari/terms/evari-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evari-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evari/privacy/evari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evari/compliance/evari-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evari-compliance.yml
- group: other
  href: https://artifacts.apis.io/evari/eligibility/evari-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evari-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evari/ai-preferences/evari-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evari-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evari/data-license/evari-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evari-data-license.yml
created: '2026-07-25'
description: Evari is an insurance technology company founded in Sydney by Daniel Fogarty (former CEO of Zurich Australia and New Zealand), Robert Jeffery and Brack Norris, and now operating as Evari Services UK Ltd. It launched as a digital small-business and trades insurance brand at evari.insure, a Lloyd's coverholder with direct and partner distribution, then moved upstream into core systems with CloudStream, a cloud-native policy administration platform covering quote, bind and issue through endorsement, renewal and cancellation, broker and MGA portals, appetite and eligibility rules, commission tracking and policyholder self-service. Its current positioning is insurance AI operations for brokers, MGAs and insurers, delivered as 30-day assistant deployment sprints powered by the third-party QuivaWorks platform. Evari publishes no developer portal and no API reference, and every running API host is tenant-scoped and closed - api.cloudstream.evari.tech returns 404 unauthenticated, api.envest.evari.tech
  returns 502, and the customer and admin applications are login walls. One real first-party contract does exist off-portal - Evari published its Quotes microservice to npm as evari-quotes-api, and that tarball ships a generated Swagger 2.0 document of 49 paths and 56 operations plus a draft-07 JSON Schema set of 369 definitions, both harvested here. Evari is otherwise a consumer of other vendors' APIs, integrating into Socotra, Vertafore AMS360 and Sagitta, Applied Epic and Guidewire read access, and no ACORD, AL3 or IVANS reference appears anywhere on its site, in its help centre or in its data model.
finops:
- has_sources: true
  method: derived
  name: Evari Finops
  primary_unit: platform subscription
  service_category: ''
  slug: evari-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Evari Contracts Types
  property_count: 0
  slug: evari-contracts-types
layout: provider
modified: '2026-07-25'
name: Evari
nav: Providers
network: true
overview: 'Evari publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Quotes API. Tagged areas include Insurance, Australia, Insurtech, Policy Administration, and Core Systems.


  The Evari catalog on APIs.io includes 1 Spectral governance ruleset.


  Evari''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, authentication, and 34 more developer resources.'
plans:
- name: Evari Plans
  plan_count: 6
  slug: evari-plans
- name: Evari Price Estimates
  plan_count: 0
  slug: evari-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Evari API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 6
  slug: evari-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 16.6
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.9
    catalog_earned_first_party: 12.0
    catalog_gap: 53.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evari/evari-2026-07-25T213710.png
security:
- kind: authentication
  name: Evari Authentication
  slug: evari-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Evari Domain Security
  slug: evari-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Evari Vulnerability Disclosure
  slug: evari-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Evari Trust Center
  slug: evari-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: Evari broker quote lifecycle
  slug: evari-broker-quote-lifecycle
  url: https://artifacts.apis.io/evari/skills/evari-broker-quote-lifecycle.md
- name: Evari price a mid-term endorsement
  slug: evari-price-an-endorsement
  url: https://artifacts.apis.io/evari/skills/evari-price-an-endorsement.md
- name: Evari public quote to confirmation
  slug: evari-public-quote-to-confirmation
  url: https://artifacts.apis.io/evari/skills/evari-public-quote-to-confirmation.md
- name: Evari refer a quote to an underwriter
  slug: evari-refer-quote-to-underwriter
  url: https://artifacts.apis.io/evari/skills/evari-refer-quote-to-underwriter.md
slug: evari
tags:
- Insurance
- Australia
- Insurtech
- Policy Administration
- Core Systems
- Property and Casualty
- Underwriting
- Claims
- Brokerage
- MGA
- Artificial Intelligence
- Quoting
- Endorsements
website: https://evari.tech/
---
