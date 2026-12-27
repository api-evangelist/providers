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
  band: agent-ready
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: JAGGAER Agentic Access
  operation_count: 50
  slug: jaggaer-agentic-access
  summary_line: 50 operations · 20 acting
api_count: 3
apis:
- baseURL: https://ches.aso-api.jaggaer.com/
  baseurl_source: declared
  description: Asynchronous process status operations
  name: JAGGAER Async API
  slug: jaggaer-async-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Event attribute management
  name: JAGGAER Attributes API
  slug: jaggaer-attributes-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Award scenario retrieval
  name: JAGGAER Awards API
  slug: jaggaer-awards-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Bid submission retrieval
  name: JAGGAER Bids API
  slug: jaggaer-bids-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Event contact management
  name: JAGGAER Contacts API
  slug: jaggaer-contacts-api
- baseURL: https://ches.aso-api.jaggaer.com/
  baseurl_source: declared
  description: Customer host management operations
  name: JAGGAER Customer Hosts API
  slug: jaggaer-customer-hosts-api
- baseURL: https://ches.aso-api.jaggaer.com/
  baseurl_source: declared
  description: Sourcing event operations
  name: JAGGAER Events API
  slug: jaggaer-events-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Event item management
  name: JAGGAER Items API
  slug: jaggaer-items-api
- baseURL: https://quay.aso-api.jaggaer.com
  baseurl_source: contract
  description: Optimization job management operations
  name: JAGGAER Jobs API
  slug: jaggaer-jobs-api
- baseURL: https://ches.aso-api.jaggaer.com/
  baseurl_source: declared
  description: Location and rate structure operations
  name: JAGGAER Locations API
  slug: jaggaer-locations-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Event rate retrieval
  name: JAGGAER Rates API
  slug: jaggaer-rates-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Event scenario retrieval
  name: JAGGAER Scenarios API
  slug: jaggaer-scenarios-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Event supplier management
  name: JAGGAER Suppliers API
  slug: jaggaer-suppliers-api
- baseURL: https://ches.aso-api.jaggaer.com/
  baseurl_source: declared
  description: Template management operations
  name: JAGGAER Templates API
  slug: jaggaer-templates-api
- baseURL: https://ees.aso-api.jaggaer.com
  baseurl_source: contract
  description: Entity upload URL generation
  name: JAGGAER Uploads API
  slug: jaggaer-uploads-api
- baseURL: https://ches.aso-api.jaggaer.com/
  baseurl_source: declared
  description: User administration operations
  name: JAGGAER Users API
  slug: jaggaer-users-api
- description: 'REST/JSON API surface for the JAGGAER (formerly SciQuest) Advanced Sourcing Optimizer, secured with OAuth 2.0 client-credentials. Grouped into the Customer Host Entity Service (query ASO events for a '
  name: JAGGAER Advanced Sourcing Optimizer (ASO) API
  slug: jaggaer-advanced-sourcing-optimizer-aso-api
artifact_total: 50
asyncapis:
- description: ''
  name: Sciquest Webhooks
  slug: sciquest-webhooks
collections:
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async API
  slug: open-jaggaer-async-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Attributes API
  slug: open-jaggaer-attributes-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Awards API
  slug: open-jaggaer-awards-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Bids API
  slug: open-jaggaer-bids-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Contacts API
  slug: open-jaggaer-contacts-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Customer Hosts API
  slug: open-jaggaer-customer-hosts-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Events API
  slug: open-jaggaer-events-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Items API
  slug: open-jaggaer-items-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Jobs API
  slug: open-jaggaer-jobs-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Locations API
  slug: open-jaggaer-locations-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Rates API
  slug: open-jaggaer-rates-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Scenarios API
  slug: open-jaggaer-scenarios-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Suppliers API
  slug: open-jaggaer-suppliers-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Templates API
  slug: open-jaggaer-templates-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Uploads API
  slug: open-jaggaer-uploads-api
- collection_type: open
  name: JAGGAER ASO Customer Host Entity Service Async Users API
  slug: open-jaggaer-users-api
common:
- group: other
  href: https://artifacts.apis.io/jaggaer/capabilities/jaggaer-capability-edges.yml
  title: JAGGAER Business Capability Map
  type: CapabilityMap
  url: capabilities/jaggaer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jaggaer/agentic-access/jaggaer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jaggaer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jaggaer/security/jaggaer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaggaer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jaggaer/authentication/jaggaer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jaggaer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.jaggaer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://asodocs.jaggaer.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Jaggaer-Direct
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jaggaer/
- group: company
  title: ''
  type: Blog
  url: https://www.jaggaer.com/blog
- group: other
  title: ''
  type: X
  url: https://x.com/jaggaerpro
- group: operate
  title: ''
  type: Support
  url: https://www.jaggaer.com/support
- group: build
  title: ''
  type: Integrations
  url: https://www.jaggaer.com/solutions/integrations
- group: commercial
  href: https://artifacts.apis.io/jaggaer/plans/jaggaer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jaggaer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jaggaer/rate-limits/jaggaer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jaggaer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jaggaer/finops/jaggaer-finops.yml
  title: ''
  type: FinOps
  url: finops/jaggaer-finops.yml
created: '2026-06-13'
description: JAGGAER is an AI-powered procurement and supplier management platform serving 1,400+ enterprises worldwide, managing $2.9 trillion in annual spend and connecting 13 million suppliers globally. The platform provides REST APIs for sourcing optimization, contract management, supplier information management, purchasing, and spend analytics. JAGGAER's Advanced Sourcing Optimizer (ASO) APIs enable system-to-system integration using OAuth 2.0 bearer tokens and API keys to automate procurement workflows across source-to-pay and procure-to-pay use cases. The platform integrates with 40+ ERP systems including SAP, Oracle, Workday, and Microsoft Dynamics, supporting bidirectional communications for enterprise procurement automation.
examples:
- key_count: 2
  name: JAGGAER Async Status Response
  slug: jaggaer-async-status-response
- key_count: 2
  name: JAGGAER Create Event Request
  slug: jaggaer-create-event-request
- key_count: 16
  name: JAGGAER Job Response
  slug: jaggaer-job-response
- key_count: 5
  name: JAGGAER Submit Job Request
  slug: jaggaer-submit-job-request
- key_count: 1
  name: JAGGAER Submit Job Response
  slug: jaggaer-submit-job-response
finops:
- has_sources: false
  method: generated
  name: JAGGAER Finops
  primary_unit: ''
  service_category: ''
  slug: jaggaer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jaggaer.png
json_schemas:
- name: JAGGAER Quay Optimization Job
  property_count: 18
  slug: jaggaer-optimization-job
- name: JAGGAER Sourcing Event
  property_count: 10
  slug: jaggaer-sourcing-event
jsonld:
- class_count: 0
  name: Jaggaer Context
  property_count: 63
  slug: jaggaer-context
layout: provider
modified: '2026-06-13'
name: JAGGAER
nav: Providers
network: true
overview: 'JAGGAER publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Async API, Attributes API, Awards API, and 14 more. Tagged areas include Procurement, Sourcing, Supplier Management, Contracts, and Spend Analytics.


  The JAGGAER catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JAGGAER''s developer surface includes authentication, documentation, engineering blog, support, and 11 more developer resources.'
plans:
- name: JAGGAER Plans Pricing
  plan_count: 4
  slug: jaggaer-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: JAGGAER Rate Limits
  slug: jaggaer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JAGGAER — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: jaggaer-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.63
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 28.0
    contract_quality: 63.8
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jaggaer/jaggaer-2026-06-20T183653.png
security:
- kind: authentication
  name: JAGGAER Authentication
  slug: jaggaer-authentication
  summary_line: apiKey/http · 2 schemes
- kind: authentication
  name: Sciquest Authentication
  slug: sciquest-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: JAGGAER Domain Security
  slug: jaggaer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jaggaer
tags:
- Procurement
- Sourcing
- Supplier Management
- Contracts
- Spend Analytics
- eProcurement
- Source-to-Pay
- Procure-to-Pay
website: https://www.jaggaer.com/
---
