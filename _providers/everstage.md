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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Everstage Agentic Access
  operation_count: 9
  slug: everstage-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.everstage.com
  baseurl_source: declared
  description: This section contains endpoints you can use to read information present in datasheets on your Everstage account.
  name: Everstage Datasheet API
  slug: everstage-datasheet-api
- baseURL: https://api.everstage.com
  baseurl_source: declared
  description: Use these APIs to sync quotes with your CRM and billing systems, power off-platform reporting and analysis, and build custom workflows using middleware such as Zapier or internal automation tools.
  name: Everstage Everstage CPQ API
  slug: everstage-everstage-cpq-api
- baseURL: https://api.everstage.com
  baseurl_source: declared
  description: This section contains endpoints you can use to get the list of users in your Everstage account. You can then use this information as filters while querying datasheets.
  name: Everstage User API
  slug: everstage-user-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/everstage/capabilities/everstage-capability-edges.yml
  title: Everstage Business Capability Map
  type: CapabilityMap
  url: capabilities/everstage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/everstage/agentic-access/everstage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everstage-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/everstage/rules/everstage-rules.yml
  title: ''
  type: Spectral
  url: rules/everstage-rules.yml
- group: design
  href: https://artifacts.apis.io/everstage/json-ld/everstage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everstage-context.jsonld
- group: design
  href: https://artifacts.apis.io/everstage/vocabulary/everstage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everstage-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everstage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everstage/data-model/everstage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everstage-data-model.yml
- group: design
  href: https://artifacts.apis.io/everstage/conventions/everstage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everstage-conventions.yml
- group: design
  href: https://artifacts.apis.io/everstage/conventions/everstage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everstage-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everstage/security/everstage-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/everstage-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/everstage/errors/everstage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everstage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everstage/conformance/everstage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everstage-conformance.yml
- group: other
  href: https://artifacts.apis.io/everstage/hosts/everstage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everstage-hosts.yml
- group: other
  href: https://artifacts.apis.io/everstage/vendors/everstage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everstage-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everstage.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.everstage.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everstage.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.everstage.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.everstage.com/press
- group: start
  title: ''
  type: Login
  url: https://app.everstage.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.everstage.com/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://www.everstage.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.everstage.com/sales-commission/onboarding-new-sales-reps-into-your-commission-plan
- group: auth
  href: https://artifacts.apis.io/everstage/authentication/everstage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everstage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everstage/security/everstage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/everstage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/everstage/security/everstage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everstage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.everstage.com/
created: '2026-12-01'
description: Everstage provides a cloud-based platform for sales compensation, commission tracking, and quota management. The solution helps revenue operations teams automate incentive calculations, gain real‑time visibility into earnings, and ensure audit‑ready payouts. Targeting hyper‑growth enterprises, Everstage supports complex plans across industries such as SaaS, finance, telecommunications, and manufacturing, offering integrations with CRM and ERP systems. The company is headquartered in New York, USA, with additional offices in Chennai, India, and serves over 200 customers worldwide.
image: https://cdn.prod.website-files.com/5f2fd61608fd62471b38ff8a/6a1da4dd0eeda901f06c867e_25dfcba683d0f7fc5223b229e5acab6f_Everstage%20open%20graph.jpg
json_schemas:
- name: DatasheetSchemaModel
  property_count: 9
  slug: everstage-datasheet-schema-model
- name: QuoteDetailsV2Model
  property_count: 62
  slug: everstage-quote-details-v2-model
- name: QuoteStatusRequestModel
  property_count: 3
  slug: everstage-quote-status-request-model
- name: QuoteStatusResponseModel
  property_count: 7
  slug: everstage-quote-status-response-model
- name: QuoteUpdateRequestModel
  property_count: 3
  slug: everstage-quote-update-request-model
- name: QuoteUpdateResponseModel
  property_count: 5
  slug: everstage-quote-update-response-model
jsonld:
- class_count: 43
  name: Everstage Context
  property_count: 198
  slug: everstage-context
layout: provider
modified: '2026-12-01'
name: Everstage
nav: Providers
network: true
overview: 'Everstage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Datasheet API, Everstage CPQ API, and User API. Tagged areas include Sales Compensation, Commission Tracking, CPQ, Revenue Operations, and Finance.


  The Everstage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Everstage''s developer surface includes pricing, documentation, engineering blog, getting-started guide, authentication, and 22 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Everstage API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: everstage-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.76
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 69.5
    developer_ergonomics: 36.6
    discoverability: 67.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Everstage Authentication
  slug: everstage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Everstage Domain Security
  slug: everstage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Everstage Vulnerability Disclosure
  slug: everstage-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: everstage-manage-quote
  slug: everstage-manage-quote
  url: https://artifacts.apis.io/everstage/skills/everstage-manage-quote.md
- name: everstage-retrieve-datasheet-data
  slug: everstage-retrieve-datasheet-data
  url: https://artifacts.apis.io/everstage/skills/everstage-retrieve-datasheet-data.md
slug: everstage
tags:
- Sales Compensation
- Commission Tracking
- CPQ
- Revenue Operations
- Finance
- Planning
- Enterprise Software
website: https://www.everstage.com/
---
