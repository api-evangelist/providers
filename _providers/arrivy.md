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
    error_semantics: derived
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Arrivy Agentic Access
  operation_count: 18
  slug: arrivy-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 4
apis:
- baseURL: https://app.arrivy.com/api
  baseurl_source: declared
  description: The Entity APIs API from Arrivy — 3 operation(s) for entity apis.
  name: Arrivy Entity APIs API
  slug: arrivy-entity-apis-api
- baseURL: https://app.arrivy.com/api
  baseurl_source: declared
  description: The Location Report APIs API from Arrivy — 3 operation(s) for location report apis.
  name: Arrivy Location Report APIs API
  slug: arrivy-location-report-apis-api
- baseURL: https://app.arrivy.com/api
  baseurl_source: declared
  description: The Task APIs API from Arrivy — 3 operation(s) for task apis.
  name: Arrivy Task APIs API
  slug: arrivy-task-apis-api
- baseURL: https://app.arrivy.com/api
  baseurl_source: declared
  description: The Task Status APIs API from Arrivy — 3 operation(s) for task status apis.
  name: Arrivy Task Status APIs API
  slug: arrivy-task-status-apis-api
artifact_total: 10
asyncapis:
- description: ''
  name: Arrivy Webhooks
  slug: arrivy-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/arrivy/agentic-access/arrivy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arrivy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arrivy/plans/arrivy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arrivy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arrivy/rules/arrivy-rules.yml
  title: ''
  type: Spectral
  url: rules/arrivy-rules.yml
- group: design
  href: https://artifacts.apis.io/arrivy/vocabulary/arrivy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arrivy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arrivy/asyncapi/arrivy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arrivy-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/arrivy/authentication/arrivy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arrivy-authentication.yml
- group: design
  href: https://artifacts.apis.io/arrivy/errors/arrivy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arrivy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arrivy/conformance/arrivy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arrivy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arrivy/llms/arrivy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arrivy-llms.txt
- group: other
  href: https://artifacts.apis.io/arrivy/hosts/arrivy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrivy-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrivy/vendors/arrivy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrivy-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.arrivy.com/signup/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.arrivy.com/developer-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://app.arrivy.com/developer-portal/building-blocks#getting-started-1
- group: auth
  href: https://artifacts.apis.io/arrivy/security/arrivy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrivy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arrivy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.arrivy.com/developer-portal/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arrivy.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arrivy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arrivy.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.arrivy.com/blog/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.arrivy.com/contact-us/
created: '2026-11-15'
description: Arrivy provides a cloud-based Operations platform that enables field service teams to schedule, dispatch, track, and manage jobs across services, delivery, and field workflows. The platform offers features such as AI TalkThrough, crew management, digital forms, route optimization, and integrated customer communications. It supports integrations with HubSpot, Google Calendar, Salesforce, Xero, and many others, helping organizations streamline operations and improve efficiency.
image: https://www.arrivy.com/wp-content/uploads/wp-uploads/arrivy-logo.png
layout: provider
modified: '2026-11-15'
name: Arrivy
nav: Providers
network: true
overview: 'Arrivy publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Entity APIs API, Location Report APIs API, Task APIs API, and 1 more. Tagged areas include Company, Field Service Management, Operations Software, Cloud Platform, and Integration.


  The Arrivy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Arrivy''s developer surface includes authentication, signup flow, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Arrivy Plans Pricing
  plan_count: 3
  slug: arrivy-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Arrivy API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: arrivy-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arrivy/arrivy-2026-12-08T192844.png
security:
- kind: authentication
  name: Arrivy Authentication
  slug: arrivy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Arrivy Domain Security
  slug: arrivy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arrivy
tags:
- Company
- Field Service Management
- Operations Software
- Cloud Platform
- Integration
website: https://arrivy.com/
---
