---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: false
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides REST API for monitoring automation as described on the API feature page.
  name: Dotcom-Monitor API
  slug: dotcom-monitor-api
- baseURL: https://api.dotcom-monitor.com
  baseurl_source: declared
  description: Dotcom-Monitor API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Dotcom-Monitor API
  slug: dotcom-monitor-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/dotcom-monitor-com/plans/dotcom-monitor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotcom-monitor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dotcom-monitor-com/rules/dotcom-monitor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dotcom-monitor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dotcom-monitor-com/json-ld/dotcom-monitor-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dotcom-monitor-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dotcom-monitor-com/vocabulary/dotcom-monitor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dotcom-monitor-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dotcom-monitor-com/data-model/dotcom-monitor-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dotcom-monitor-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dotcom-monitor-com/conformance/dotcom-monitor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dotcom-monitor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dotcom-monitor-com/llms/dotcom-monitor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dotcom-monitor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/dotcom-monitor-com/hosts/dotcom-monitor-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dotcom-monitor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dotcom-monitor-com/vendors/dotcom-monitor-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dotcom-monitor-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.dotcom-monitor.com/features/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dotcom-monitor.com/
- group: start
  title: ''
  type: SignUp
  url: https://affiliate.dotcom-monitor.com/sign-up.aspx
- group: auth
  title: ''
  type: Security
  url: https://www.dotcom-monitor.com/features/security/
- group: company
  title: ''
  type: Blog
  url: https://www.dotcom-monitor.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dotcom-monitor.com/wiki/knowledge-base/playwright-monitoring/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dotcom-monitor
- group: auth
  href: https://artifacts.apis.io/dotcom-monitor-com/security/dotcom-monitor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotcom-monitor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dotcom-monitor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dotcom-monitor.com/wiki/knowledge-base/getting-started-with-the-api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.dotcom-monitor.com/features/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dotcom-monitor.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dotcom-monitor.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dotcom-monitor.com/privacy-policy/
coverage:
  checked: '2026-12-25'
  detail: API base URL returns 401 Unauthorized without credentials.
  evidence:
  - status: 401
    url: https://api.dotcom-monitor.com/config_api_v1/
  reason: auth-required
  state: gated
created: '2026-12-25'
description: Dotcom-Monitor provides website and API monitoring services, offering real‑browser testing, synthetic checks, and performance analytics. Their platform includes uptime monitoring, SSL certificate checks, DNS blacklist detection, and detailed reporting dashboards. Users can automate monitoring via a REST API and XML Reporting Service, integrate with tools like Postman and Insomnia, and access a knowledge‑base for setup and troubleshooting.
image: https://www.dotcom-monitor.com/wp-content/uploads/website-monitoring-dashboard-1.png
json_schemas:
- name: PostCheckinRequest
  property_count: 2
  slug: dotcom-monitor-com-post-checkin-request
- name: PostConfigApiV1DevicesRequest
  property_count: 5
  slug: dotcom-monitor-com-post-config-api-v1-devices-request
- name: PostOrderRequest
  property_count: 3
  slug: dotcom-monitor-com-post-order-request
jsonld:
- class_count: 3
  name: Dotcom Monitor Com Context
  property_count: 10
  slug: dotcom-monitor-com-context
layout: provider
modified: '2026-12-25'
name: Dotcom-Monitor
nav: Providers
network: true
overview: 'Dotcom-Monitor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Performance, Synthetic Testing, and Uptime.


  The Dotcom-Monitor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dotcom-Monitor''s developer surface includes support, signup flow, engineering blog, getting-started guide, documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: Dotcom-Monitor Plans Pricing
  plan_count: 8
  slug: dotcom-monitor-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Dotcom-Monitor API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: dotcom-monitor-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 38.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dotcom-Monitor Domain Security
  slug: dotcom-monitor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dotcom-monitor-com
tags:
- Monitoring
- Performance
- Synthetic Testing
- Uptime
website: https://www.dotcom-monitor.com/
---
