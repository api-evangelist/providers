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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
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
    openapi_examples: partial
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Tidio Agentic Access
  operation_count: 26
  slug: tidio-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 1
apis:
- description: Real-time event notifications delivered via HTTP POST to a configured endpoint. Webhooks are available exclusively on Plus and Premium plans and are configured via the Developer panel. Supports signat
  name: Tidio Webhooks
  slug: tidio-webhooks
- description: JavaScript SDK for embedding and customizing the Tidio chat widget on websites. Supports user tracking, custom bot triggers, and behavioral customization. Available to all plan tiers.
  name: Tidio Widget SDK
  slug: tidio-widget-sdk
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Manage contacts (website visitors identified by name, email, or phone)
  name: Tidio Contacts API
  slug: tidio-contacts-api
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Retrieve department information
  name: Tidio Departments API
  slug: tidio-departments-api
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Lyro AI data sources and ticket answering
  name: Tidio Lyro API
  slug: tidio-lyro-api
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Retrieve operator (chat agent) information
  name: Tidio Operators API
  slug: tidio-operators-api
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Product catalog for Lyro AI recommendations
  name: Tidio Products API
  slug: tidio-products-api
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Retrieve project information
  name: Tidio Project API
  slug: tidio-project-api
- baseURL: https://api.tidio.co
  baseurl_source: declared
  description: Manage email tickets and replies
  name: Tidio Tickets API
  slug: tidio-tickets-api
artifact_total: 30
collections:
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts API
  slug: open-tidio-contacts-api
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts Departments API
  slug: open-tidio-departments-api
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts Lyro API
  slug: open-tidio-lyro-api
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts Operators API
  slug: open-tidio-operators-api
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts Products API
  slug: open-tidio-products-api
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts Project API
  slug: open-tidio-project-api
- collection_type: open
  name: Tidio OpenAPI (REST) Contacts Tickets API
  slug: open-tidio-tickets-api
common:
- group: other
  href: https://artifacts.apis.io/tidio/capabilities/tidio-capability-edges.yml
  title: Tidio Business Capability Map
  type: CapabilityMap
  url: capabilities/tidio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tidio/agentic-access/tidio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tidio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tidio/security/tidio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tidio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tidio/security/tidio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tidio/authentication/tidio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tidio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tidio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tidio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tidio.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tidio.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tidio.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tidio-ltd
- group: other
  title: ''
  type: X
  url: https://twitter.com/tidiochat
- group: commercial
  href: https://artifacts.apis.io/tidio/plans/tidio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tidio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tidio/rate-limits/tidio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tidio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tidio/finops/tidio-finops.yml
  title: ''
  type: FinOps
  url: finops/tidio-finops.yml
- group: design
  href: https://artifacts.apis.io/tidio/vocabulary/tidio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tidio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tidio/json-ld/tidio-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/tidio-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tidio.com/feed/
created: 2026-06-12
description: Tidio is a customer service platform used by over 300,000 businesses that combines live chat, AI-powered chatbots (Lyro AI), and email ticketing into a unified support workspace. The platform exposes a REST OpenAPI for managing contacts, conversations, and tickets, a Webhooks system for real-time event notifications, and a JavaScript Widget SDK for front-end customization. API access uses paired client-id and client-secret headers and is gated by plan tier, with full OpenAPI access available on Plus and Premium plans. Rate limits range from 10 requests per minute on entry plans to 120 requests per minute on Premium. Tidio also offers an AI automation product called Flows for proactive visitor engagement via a no-code builder.
examples:
- key_count: 2
  name: Tidio Get Contacts Example
  slug: tidio-get-contacts-example
- key_count: 2
  name: Tidio Get Tickets Example
  slug: tidio-get-tickets-example
finops:
- has_sources: true
  method: derived
  name: Tidio Finops
  primary_unit: add-on
  service_category: ''
  slug: tidio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tidio.png
json_schemas:
- name: Tidio Contact
  property_count: 12
  slug: tidio-contact
- name: Tidio Ticket
  property_count: 11
  slug: tidio-ticket
jsonld:
- class_count: 50
  name: Tidio Context
  property_count: 3
  slug: tidio-context
layout: provider
modified: '2026-06-12'
name: Tidio
nav: Providers
network: true
overview: 'Tidio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Contacts API, Departments API, Lyro API, and 6 more. Tagged areas include Live Chat, Chatbots, Customer Service, Artificial Intelligence, and Help Desk.


  The Tidio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tidio''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Tidio Plans Pricing
  plan_count: 8
  slug: tidio-plans-pricing
- name: Tidio Price Estimates
  plan_count: 0
  slug: tidio-price-estimates
random_paper: 17
rate_limits:
- limit_count: 6
  name: Tidio Rate Limits
  slug: tidio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tidio — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tidio-jsonschema-spectral-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 17.9
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 23.5
    contract_quality: 63.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/tidio/tidio-2026-06-20T195338.png
security:
- kind: authentication
  name: Tidio Authentication
  slug: tidio-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tidio Domain Security
  slug: tidio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tidio Trust Center
  slug: tidio-trust-center
  summary_line: SOC 2, GDPR
slug: tidio
tags:
- Live Chat
- Chatbots
- Customer Service
- Artificial Intelligence
- Help Desk
- Ticketing
- Conversations
- Contacts
- Webhook
- Widgets
- Conversational AI
website: https://www.tidio.com/
---
