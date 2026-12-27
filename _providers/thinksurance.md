---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agent_skills: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Thinksurance Agentic Access
  operation_count: 16
  slug: thinksurance-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 2
apis:
- description: Forward (IPN) API for connecting a partner CRM or agency management system (MVP) to Thinksurance - accounts, brokers, agency numbers, general lists (products, professions, industries, insurers), broke
  name: Thinksurance Forward API V1.1
  slug: forward-api
- baseURL: https://rest.thinksurance.de/api/public/v2
  baseurl_source: declared
  description: The Notification API from Thinksurance, for notification.
  name: Thinksurance Notification API
  slug: thinksurance-notification-api
- baseURL: https://rest.thinksurance.de/api/public/v2
  baseurl_source: declared
  description: The OpenVIVA API from Thinksurance, for openviva.
  name: Thinksurance Open VIVA API
  slug: thinksurance-openviva-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/thinksurance/agentic-access/thinksurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thinksurance-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thinksurance/plans/thinksurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thinksurance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/rules/thinksurance-rules.yml
  title: ''
  type: Spectral
  url: rules/thinksurance-rules.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/json-ld/thinksurance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thinksurance-context.jsonld
- group: design
  href: https://artifacts.apis.io/thinksurance/vocabulary/thinksurance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thinksurance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/data-model/thinksurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thinksurance-data-model.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/conventions/thinksurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thinksurance-conventions.yml
- group: start
  href: https://artifacts.apis.io/thinksurance/sandbox/thinksurance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thinksurance-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/thinksurance/authentication/thinksurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thinksurance-authentication.yml
- group: operate
  href: https://artifacts.apis.io/thinksurance/lifecycle/thinksurance-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/thinksurance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/lifecycle/thinksurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thinksurance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/errors/thinksurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thinksurance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thinksurance/conformance/thinksurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thinksurance-conformance.yml
- group: other
  href: https://artifacts.apis.io/thinksurance/overlays/thinksurance-notification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thinksurance-notification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/thinksurance/well-known/thinksurance-thinksurance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thinksurance-thinksurance-security.txt
- group: agent
  href: https://artifacts.apis.io/thinksurance/well-known/thinksurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thinksurance-well-known.yml
- group: other
  href: https://artifacts.apis.io/thinksurance/hosts/thinksurance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thinksurance-hosts.yml
- group: build
  href: https://artifacts.apis.io/thinksurance/integrations/thinksurance-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thinksurance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thinksurance/vendors/thinksurance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thinksurance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thinksurance/security/thinksurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinksurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinksurance.de/
- group: docs
  title: ''
  type: Documentation
  url: https://thinksurance.atlassian.net/wiki/spaces/TSWIKI/pages/3156541731/Thinksurance+Public+API
- group: company
  title: ''
  type: Blog
  url: https://thinksurance.de/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://thinksurance.de/preise/
- group: operate
  title: ''
  type: HelpCenter
  url: https://edu.thinksurance.de/knowledge
- group: operate
  title: ''
  type: Support
  url: https://thinksurance.de/kontakt/
- group: start
  title: ''
  type: SignUp
  url: https://thinksurance.de/demo-vereinbaren/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinksurance.de/datenschutzerklaerung/
- group: other
  title: ''
  type: Imprint
  url: https://thinksurance.de/impressum/
- group: company
  title: ''
  type: AboutUs
  url: https://thinksurance.de/ueber-uns/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thinksurance-gmbh/
created: '2026-12-23'
description: Thinksurance GmbH (Frankfurt am Main) runs a digital platform for commercial and industrial insurance (Gewerbe- und Industrieversicherungen) that connects brokers, exclusive agents, banks and savings banks, pools and insurers/MGAs. Its products include the Advisory Suite for end-to-end broker advisory and policy servicing, Consult Direct for embedding digital advisory journeys in a partner's own environment (its site notes an API lets partners build their own frontend), and the Data Suite for making commercial-insurance data usable. It also operates a US site at thinksurance.us.
image: https://thinksurance.de/wp-content/uploads/2021/09/Vorschaubild_Social-Media.png
json_schemas:
- name: dto.ContractResponseDTO
  property_count: 3
  slug: thinksurance-dto-contract-response-dto
- name: dto.CustomerResponseDTO
  property_count: 3
  slug: thinksurance-dto-customer-response-dto
- name: dto.InquiryResponseDTO
  property_count: 3
  slug: thinksurance-dto-inquiry-response-dto
- name: dto.OfferResponseDTO
  property_count: 3
  slug: thinksurance-dto-offer-response-dto
- name: dto.QuestionnaireResponseDTO
  property_count: 3
  slug: thinksurance-dto-questionnaire-response-dto
- name: dto.TenderResponseDTO
  property_count: 3
  slug: thinksurance-dto-tender-response-dto
jsonld:
- class_count: 63
  name: Thinksurance Context
  property_count: 209
  slug: thinksurance-context
layout: provider
modified: '2026-12-24'
name: Thinksurance
nav: Providers
network: true
overview: 'Thinksurance publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Notification API, Open VIVA API, and 1 more. Tagged areas include Company, Insurance, Insurtech, Commercial Insurance, and Industrial Insurance.


  The Thinksurance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Thinksurance''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, support, signup flow, and 24 more developer resources.'
plans:
- name: Thinksurance Plans Pricing
  plan_count: 3
  slug: thinksurance-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Thinksurance Rate Limits
  slug: thinksurance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Thinksurance API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: thinksurance-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 16.6
      score: 18.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.47
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Thinksurance Authentication
  slug: thinksurance-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Thinksurance Domain Security
  slug: thinksurance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thinksurance
tags:
- Company
- Insurance
- Insurtech
- Commercial Insurance
- Industrial Insurance
- Insurance Brokers
- Germany
website: https://thinksurance.de/
---
