---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Unisys Agentic Access
  operation_count: 7
  slug: unisys-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 4
apis:
- baseURL: https://stealth-server:8448
  baseurl_source: declared
  description: Isolate and un-isolate both endpoints and users simultaneously
  name: Unisys Combined Isolation API
  slug: unisys-combined-isolation-api
- baseURL: https://stealth-server:8448
  baseurl_source: declared
  description: Isolate and un-isolate endpoints from the Stealth network
  name: Unisys Endpoint Isolation API
  slug: unisys-endpoint-isolation-api
- baseURL: https://stealth-server:8448
  baseurl_source: declared
  description: Retrieve Stealth network role configurations
  name: Unisys Roles API
  slug: unisys-roles-api
- baseURL: https://stealth-server:8448
  baseurl_source: declared
  description: Isolate and un-isolate users from the Stealth network
  name: Unisys User Isolation API
  slug: unisys-user-isolation-api
artifact_total: 29
collections:
- collection_type: open
  name: Unisys Stealth Eco Combined Isolation API
  slug: open-unisys-combined-isolation-api
- collection_type: open
  name: Unisys Stealth Eco Combined Isolation Endpoint Isolation API
  slug: open-unisys-endpoint-isolation-api
- collection_type: open
  name: Unisys Stealth Eco Combined Isolation Roles API
  slug: open-unisys-roles-api
- collection_type: open
  name: Unisys Stealth Eco Combined Isolation User Isolation API
  slug: open-unisys-user-isolation-api
common:
- group: commercial
  href: https://artifacts.apis.io/unisys/plans/unisys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unisys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unisys/rate-limits/unisys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unisys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unisys/finops/unisys-finops.yml
  title: ''
  type: FinOps
  url: finops/unisys-finops.yml
- group: company
  title: ''
  type: Website
  url: https://unisys.com
- group: agent
  href: https://artifacts.apis.io/unisys/agentic-access/unisys-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unisys-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unisys/security/unisys-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unisys-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unisys/security/unisys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unisys-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unisys/authentication/unisys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unisys-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.unisys.com/blog/
created: '2025-02-06'
description: Unisys is a global information technology company that provides specialized solutions integrated with leading-edge security. Unisys delivers digital workplace services, cloud and infrastructure services, and enterprise computing solutions including the ClearPath mainframe platform and the Unisys Stealth zero trust security suite. Unisys serves clients across industries including financial services, government, healthcare, and transportation.
examples:
- key_count: 2
  name: Unisys Stealth Get Roles Example
  slug: unisys-stealth-get-roles-example
- key_count: 2
  name: Unisys Stealth Isolate Endpoint Example
  slug: unisys-stealth-isolate-endpoint-example
- key_count: 2
  name: Unisys Stealth Isolate User Example
  slug: unisys-stealth-isolate-user-example
finops:
- has_sources: true
  method: generated
  name: Unisys Finops
  primary_unit: ''
  service_category: IT Services
  slug: unisys-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unisys.png
json_schemas:
- name: ActionResponse
  property_count: 3
  slug: unisys-action-response
- name: IsolationRequest
  property_count: 3
  slug: unisys-isolation-request
- name: StealthRole
  property_count: 4
  slug: unisys-stealth-role
- name: UnisolationRequest
  property_count: 2
  slug: unisys-unisolation-request
json_structures:
- name: Unisys Action Response Structure
  property_count: 0
  slug: unisys-action-response-structure
- name: Unisys Isolation Request Structure
  property_count: 0
  slug: unisys-isolation-request-structure
- name: Unisys Stealth Role Structure
  property_count: 0
  slug: unisys-stealth-role-structure
jsonld:
- class_count: 0
  name: Unisys Context
  property_count: 11
  slug: unisys-context
layout: provider
modified: '2026-09-16'
name: Unisys
nav: Providers
network: true
overview: 'Unisys is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Combined Isolation API, Endpoint Isolation API, Roles API, and 1 more. Tagged areas include Fortune 1000, Security, Zero Trust, Network Security, and IT Services.


  The Unisys catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Unisys'' developer surface includes authentication, engineering blog, and 7 more developer resources.'
plans:
- name: Unisys Plans Pricing
  plan_count: 1
  slug: unisys-plans-pricing
press:
- date: ''
  title: 'New Unisys Report: AI-Powered, Employee-Focused ...'
  url: https://www.prnewswire.com/news-releases/new-unisys-report-ai-powered-employee-focused-digital-workplaces-double-the-odds-of-exceeding-revenue-targets-302636061.html
- date: ''
  title: 'Unisys: Global Technology Solutions – Keep Breaking Through'
  url: https://www.unisys.com/
- date: ''
  title: ISG Names Unisys a Leader in its 2025 Provider Lens ...
  url: https://www.unisys.com/news-release/isg-names-unisys-a-leader-in-its-2025-provider-lens-for-cybersecurity-solutions-and-services/
- date: ''
  title: Investor Relations | Earnings Releases
  url: https://www.unisys.com/investor-relations/
- date: ''
  title: Earnings Releases
  url: https://www.unisys.com/investor-relations/earnings-releases/
random_paper: 3
rate_limits:
- limit_count: 1
  name: Unisys Rate Limits
  slug: unisys-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unisys — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: unisys-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Unisys API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: unisys-spectral-rules
- authorship: unmarked
  effective_rule_count: 30
  extends: []
  name: Unisys — stealth rules
  rule_count: 30
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 14
  slug: unisys-stealth-spectral-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.5
    catalog_earned_first_party: 0.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 31.9
    developer_ergonomics: 14.0
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 23.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unisys Authentication
  slug: unisys-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unisys Domain Security
  slug: unisys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Unisys Vulnerability Disclosure
  slug: unisys-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unisys
tags:
- Fortune 1000
- Security
- Zero Trust
- Network Security
- IT Services
- Cybersecurity
- Enterprise Technology
website: https://unisys.com
---
