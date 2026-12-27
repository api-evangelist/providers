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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sophos Agentic Access
  operation_count: 2
  slug: sophos-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api1.central.sophos.com/gateway
  baseurl_source: declared
  description: Security alerts from Sophos Central
  name: Sophos Alerts API
  slug: sophos-alerts-api
- baseURL: https://api1.central.sophos.com/gateway
  baseurl_source: declared
  description: Security events from Sophos Central
  name: Sophos Events API
  slug: sophos-events-api
artifact_total: 18
collections:
- collection_type: open
  name: Sophos Central SIEM Alerts API
  slug: open-sophos-alerts-api
- collection_type: open
  name: Sophos Central SIEM API
  slug: open-sophos-central-siem
- collection_type: open
  name: Sophos Central SIEM Alerts Events API
  slug: open-sophos-events-api
common:
- group: commercial
  href: https://artifacts.apis.io/sophos/plans/sophos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sophos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sophos/rate-limits/sophos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sophos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sophos/finops/sophos-finops.yml
  title: ''
  type: FinOps
  url: finops/sophos-finops.yml
- group: other
  href: https://artifacts.apis.io/sophos/capabilities/sophos-capability-edges.yml
  title: Sophos Business Capability Map
  type: CapabilityMap
  url: capabilities/sophos-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sophos/agentic-access/sophos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sophos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sophos/security/sophos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sophos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sophos/authentication/sophos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sophos-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sophos
- group: start
  title: ''
  type: Portal
  url: https://developer.sophos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sophos.com/intro
- group: company
  title: ''
  type: Website
  url: https://www.sophos.com/
- group: operate
  title: ''
  type: Community
  url: https://community.sophos.com/sophos-central-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sophos
- group: build
  title: ''
  type: PostmanCollection
  url: https://github.com/sophos/sophos-central-apis-postman
- group: build
  title: ''
  type: Integrations
  url: https://www.sophos.com/en-us/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.sophos.com/
- group: company
  title: ''
  type: Blog
  url: https://news.sophos.com/
- group: other
  title: ''
  type: UseCases
  url: https://www.sophos.com/en-us/use-cases
- group: company
  title: ''
  type: Partners
  url: https://www.sophos.com/en-us/partners
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sophos.com/en-us/products
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.sophos.com/llms.txt
created: '2025-02-08'
description: Sophos is a global cybersecurity leader delivering advanced endpoint protection, network security, cloud security, and SIEM integration through the Sophos Central platform. The Sophos Central API enables partners, organizations, and tenants to automate security operations including alert management, event retrieval, endpoint policy enforcement, and threat response.
examples:
- key_count: 2
  name: Sophos List Alerts Example
  slug: sophos-list-alerts-example
finops:
- has_sources: false
  method: generated
  name: Sophos Finops
  primary_unit: request
  service_category: API
  slug: sophos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sophos.png
json_schemas:
- name: Sophos Alert
  property_count: 12
  slug: sophos-alert
- name: Sophos Event
  property_count: 12
  slug: sophos-event
json_structures:
- name: Sophos Alerts Response Structure
  property_count: 0
  slug: sophos-alerts-response-structure
jsonld:
- class_count: 4
  name: Sophos Context
  property_count: 11
  slug: sophos-context
layout: provider
modified: '2026-05-19'
name: Sophos
nav: Providers
network: true
overview: 'Sophos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Alerts API and Events API. Tagged areas include Cybersecurity, Endpoint Security, Security, SIEM, and Threat Detection.


  The Sophos catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sophos'' developer surface includes authentication, developer portal, documentation, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Sophos Plans Pricing
  plan_count: 3
  slug: sophos-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Sophos Rate Limits
  slug: sophos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sophos — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sophos-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Sophos API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 6
  slug: sophos-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 42.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sophos/sophos-2026-06-20T194213.png
security:
- kind: authentication
  name: Sophos Authentication
  slug: sophos-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Sophos Domain Security
  slug: sophos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sophos
tags:
- Cybersecurity
- Endpoint Security
- Security
- SIEM
- Threat Detection
- Incident Response
website: https://www.sophos.com/
---
