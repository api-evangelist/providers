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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Call Notes API from Proton.ai — 4 operation(s) for call notes.
  name: Proton.ai Call Notes API
  slug: protonai-call-notes-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Contacts API from Proton.ai — 3 operation(s) for contacts.
  name: Proton.ai Contacts API
  slug: protonai-contacts-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Custom Fields API from Proton.ai — 5 operation(s) for custom fields.
  name: Proton.ai Custom Fields API
  slug: protonai-custom-fields-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Customers API from Proton.ai — 4 operation(s) for customers.
  name: Proton.ai Customers API
  slug: protonai-customers-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Leads API from Proton.ai — 3 operation(s) for leads.
  name: Proton.ai Leads API
  slug: protonai-leads-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Opportunities API from Proton.ai — 8 operation(s) for opportunities.
  name: Proton.ai Opportunities API
  slug: protonai-opportunities-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Product Initiatives API from Proton.ai — 1 operation(s) for product initiatives.
  name: Proton.ai Product Initiatives API
  slug: protonai-product-initiatives-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Quotes API from Proton.ai — 3 operation(s) for quotes.
  name: Proton.ai Quotes API
  slug: protonai-quotes-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Recommendations API from Proton.ai — 7 operation(s) for recommendations.
  name: Proton.ai Recommendations API
  slug: protonai-recommendations-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Search API from Proton.ai — 1 operation(s) for search.
  name: Proton.ai Search API
  slug: protonai-search-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Tasks API from Proton.ai — 2 operation(s) for tasks.
  name: Proton.ai Tasks API
  slug: protonai-tasks-api
- baseURL: https://api.proton.ai
  baseurl_source: declared
  description: The Tracking API from Proton.ai — 2 operation(s) for tracking.
  name: Proton.ai Tracking API
  slug: protonai-tracking-api
- description: AI REST API returning product recommendations and performing actions in the Proton.ai distributor platform. Authenticated with a static API key in the request header. Documented as a public Postman co
  name: Proton API
  slug: proton-api
artifact_total: 32
collections:
- collection_type: open
  name: Proton Call Notes API
  slug: open-protonai-call-notes-api
- collection_type: open
  name: Proton Call Notes Contacts API
  slug: open-protonai-contacts-api
- collection_type: open
  name: Proton Call Notes Custom Fields API
  slug: open-protonai-custom-fields-api
- collection_type: open
  name: Proton Call Notes Customers API
  slug: open-protonai-customers-api
- collection_type: open
  name: Proton Call Notes Leads API
  slug: open-protonai-leads-api
- collection_type: open
  name: Proton Call Notes Opportunities API
  slug: open-protonai-opportunities-api
- collection_type: open
  name: Proton Call Notes Product Initiatives API
  slug: open-protonai-product-initiatives-api
- collection_type: open
  name: Proton Call Notes Quotes API
  slug: open-protonai-quotes-api
- collection_type: open
  name: Proton Call Notes Recommendations API
  slug: open-protonai-recommendations-api
- collection_type: open
  name: Proton Call Notes Search API
  slug: open-protonai-search-api
- collection_type: open
  name: Proton Call Notes Tasks API
  slug: open-protonai-tasks-api
- collection_type: open
  name: Proton Call Notes Tracking API
  slug: open-protonai-tracking-api
common:
- group: other
  href: https://artifacts.apis.io/protonai/capabilities/protonai-capability-edges.yml
  title: Proton.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/protonai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/protonai/skills/protonai-lead-to-opportunity.md
  title: ''
  type: AgentSkill
  url: skills/protonai-lead-to-opportunity.md
- group: agent
  href: https://artifacts.apis.io/protonai/mcp/protonai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/protonai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/protonai/security/protonai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protonai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/protonai/authentication/protonai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/protonai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/protonai/security/protonai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/protonai-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.proton.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api.proton.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.proton.ai/
- group: build
  title: ''
  type: Postman
  url: https://api.proton.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.proton.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.proton.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.proton.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.proton.ai/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proton.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proton.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/protonai/terms/protonai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/protonai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/protonai/privacy/protonai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/protonai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/protonai/eligibility/protonai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/protonai-eligibility.yml
created: '2026-07-17'
description: Proton.ai is an AI industry cloud platform built for B2B distributors, combining an AI-guided CRM, product information management, e-commerce recommendation engine, and order-capture automation on top of a distributor's existing ERP and e-commerce systems. Proton exposes a public REST API (documented via Postman at api.proton.ai) offering an AI-powered suite of endpoints for product recommendations (cart, reorder, similar items, bought-also-bought, recently viewed), behavioral tracking, and CRM operations across customers, contacts, opportunities and pipelines, quotes, leads, call notes, tasks, and tenant-defined custom fields. Authentication is a static API key supplied at onboarding and sent in the X-Api-Key header, with an X-Company tenant header scoping every request. Proton is backed by Battery Ventures and headquartered around a distribution-industry focus.
image: https://content.pstmn.io/9e57cb73-9d7b-4c3a-8915-f860c9e82380/bG9nby0yMDIzLnBuZw==
layout: provider
modified: '2026-07-20'
name: Proton.ai
nav: Providers
network: true
overview: 'Proton.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Call Notes API, Contacts API, Custom Fields API, and 10 more. Tagged areas include Company, CRM, Sales, Distribution, and Artificial Intelligence.


  The Proton.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Proton.ai''s developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Proton.ai API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: protonai-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.74
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 54.3
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 42.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/protonai/protonai-2026-09-02T152230.png
security:
- kind: authentication
  name: Proton Authentication
  slug: proton-authentication
  summary_line: apiKey · 1 scheme
- kind: authentication
  name: Proton.ai Authentication
  slug: protonai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Proton.ai Domain Security
  slug: protonai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Proton.ai Trust Center
  slug: protonai-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Capture a lead and open a CRM opportunity
  slug: protonai-lead-to-opportunity
  url: https://artifacts.apis.io/protonai/skills/protonai-lead-to-opportunity.md
- name: Serve AI product recommendations for a distributor cart
  slug: protonai-product-recommendations
  url: https://artifacts.apis.io/protonai/skills/protonai-product-recommendations.md
slug: protonai
tags:
- Company
- CRM
- Sales
- Distribution
- Artificial Intelligence
- Recommendations
- B2B
- Wholesale Distribution
website: https://www.proton.ai/
---
