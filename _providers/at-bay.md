---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: At-Bay Agentic Access
  operation_count: 12
  slug: at-bay-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.at-bay.com/v2
  baseurl_source: declared
  description: Upload submission documents and download generated policy documents.
  name: At-Bay Documents API
  slug: at-bay-documents-api
- baseURL: https://api.at-bay.com/v2
  baseurl_source: declared
  description: API health check.
  name: At-Bay Health API
  slug: at-bay-health-api
- baseURL: https://api.at-bay.com/v2
  baseurl_source: declared
  description: Manage bound policies including renewal behavior.
  name: At-Bay Policies API
  slug: at-bay-policies-api
- baseURL: https://api.at-bay.com/v2
  baseurl_source: declared
  description: Create, poll, and bind insurance quotes.
  name: At-Bay Quotes API
  slug: at-bay-quotes-api
- baseURL: https://api.at-bay.com/v2
  baseurl_source: declared
  description: Register webhook endpoints for asynchronous status callbacks.
  name: At-Bay Webhooks API
  slug: at-bay-webhooks-api
artifact_total: 26
collections:
- collection_type: open
  name: At-Bay Partner Documents API
  slug: open-at-bay-documents-api
- collection_type: open
  name: At-Bay Partner Documents Health API
  slug: open-at-bay-health-api
- collection_type: open
  name: At-Bay Partner API
  slug: open-at-bay-partner-api
- collection_type: open
  name: At-Bay Partner Documents Policies API
  slug: open-at-bay-policies-api
- collection_type: open
  name: At-Bay Partner Documents Quotes API
  slug: open-at-bay-quotes-api
- collection_type: open
  name: At-Bay Partner Documents Webhooks API
  slug: open-at-bay-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.at-bay.com/about/newsroom/
- group: other
  href: https://artifacts.apis.io/at-bay/capabilities/at-bay-capability-edges.yml
  title: At-Bay Business Capability Map
  type: CapabilityMap
  url: capabilities/at-bay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/at-bay/agentic-access/at-bay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/at-bay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/at-bay/security/at-bay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/at-bay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/at-bay/authentication/at-bay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/at-bay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.at-bay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.at-bay.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.at-bay.com/docs/getting-started
- group: docs
  title: ''
  type: Reference
  url: https://developers.at-bay.com/reference
- group: agent
  title: ''
  type: LLMs
  url: https://developers.at-bay.com/llms.txt
- group: company
  title: ''
  type: Partnerships
  url: https://www.at-bay.com/about/partnerships/
- group: other
  title: ''
  type: Brokers
  url: https://www.at-bay.com/brokers/
- group: other
  title: ''
  type: BrokerPlatform
  url: https://www.at-bay.com/brokers/platform/
- group: other
  title: ''
  type: Insurance
  url: https://www.at-bay.com/insurance/
- group: other
  title: ''
  type: CyberInsurance
  url: https://www.at-bay.com/insurance/cyber/
- group: other
  title: ''
  type: TechEO
  url: https://www.at-bay.com/insurance/tech-eo/
- group: other
  title: ''
  type: MPL
  url: https://www.at-bay.com/insurance/mpl/
- group: other
  title: ''
  type: Stance
  url: https://www.at-bay.com/stance/
- group: other
  title: ''
  type: MDR
  url: https://www.at-bay.com/stance/mdr/
- group: operate
  title: ''
  type: IncidentResponse
  url: https://www.at-bay.com/stance/incident-response/
- group: company
  title: ''
  type: Newsroom
  url: https://www.at-bay.com/news/
- group: company
  title: ''
  type: About
  url: https://www.at-bay.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.at-bay.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.at-bay.com/contact/
- group: start
  title: ''
  type: Login
  url: https://platform.at-bay.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/at-bay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/at-bay-insurance
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AtBayInsurance
- group: commercial
  href: https://artifacts.apis.io/at-bay/plans/at-bay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/at-bay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/at-bay/rate-limits/at-bay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/at-bay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/at-bay/finops/at-bay-finops.yml
  title: ''
  type: FinOps
  url: finops/at-bay-finops.yml
- group: design
  href: https://artifacts.apis.io/at-bay/vocabulary/at-bay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/at-bay-vocabulary.yml
created: '2026-05-25'
description: At-Bay is an InsurSec company that combines cyber insurance with proactive security monitoring for businesses. Headquartered in New York with offices in San Francisco and Tel Aviv, At-Bay underwrites Surplus Cyber, Surplus Tech E&O, and Surplus Miscellaneous Professional Liability (MPL) coverage and bundles them with the At-Bay Stance security platform (advisory, fraud defense, incident response) and 24/7 Managed Detection and Response (MDR) across endpoint, email (MXDR), and multi-vector surfaces. At-Bay distributes through a network of independent brokers and partners and exposes a production-grade REST Partner API (v2) that lets brokerage platforms, digital distributors, and agency management systems quote, customize, bind, renew, retrieve documents, and receive webhook callbacks for the full policy lifecycle. Demo environment at api-demo.at-bay.com lets partners integrate without going through Broker of Record clearance.
examples:
- key_count: 2
  name: At-Bay Create Quote Example
  slug: at-bay-create-quote-example
- key_count: 2
  name: At-Bay Get Quote Example
  slug: at-bay-get-quote-example
- key_count: 2
  name: At-Bay Register Webhook Example
  slug: at-bay-register-webhook-example
finops:
- has_sources: true
  method: generated
  name: At-Bay Finops
  primary_unit: ''
  service_category: ''
  slug: at-bay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/at-bay.png
json_schemas:
- name: At-Bay Policy
  property_count: 13
  slug: at-bay-policy
- name: At-Bay Quote
  property_count: 10
  slug: at-bay-quote
json_structures:
- name: At-Bay Quote Structure
  property_count: 0
  slug: at-bay-quote-structure
jsonld:
- class_count: 31
  name: At Bay Context
  property_count: 0
  slug: at-bay-context
layout: provider
modified: '2026-10-06'
name: At-Bay
nav: Providers
network: true
overview: 'At-Bay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Documents API, Health API, Policies API, and 2 more. Tagged areas include Insurance, Cyber Insurance, Insur Sec, Insurtech, and Tech E&O.


  The At-Bay catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  At-Bay''s developer surface includes engineering blog, authentication, documentation, GitHub presence, and 28 more developer resources.'
plans:
- name: At-Bay Plans Pricing
  plan_count: 4
  slug: at-bay-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: At-Bay Rate Limits
  slug: at-bay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: At-Bay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: at-bay-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: At-Bay API Rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: at-bay-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 16.6
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 66.2
    developer_ergonomics: 39.5
    discoverability: 67.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/at-bay/at-bay-2026-06-20T172516.png
security:
- kind: authentication
  name: At-Bay Authentication
  slug: at-bay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: At-Bay Domain Security
  slug: at-bay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: at-bay
tags:
- Insurance
- Cyber Insurance
- Insur Sec
- Insurtech
- Tech E&O
- Professional Liability
- MPL
- Managed Detection and Response
- MDR
- Security Monitoring
- Email Security
- Endpoint Security
- Incident Response
- Brokerage
- Quoting
- Bindings
- Policy Lifecycle
- Webhook
website: https://www.at-bay.com
---
