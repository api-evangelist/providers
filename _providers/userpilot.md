---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Userpilot Agentic Access
  operation_count: 23
  slug: userpilot-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 2
apis:
- baseURL: https://analytex.userpilot.io/v1
  baseurl_source: declared
  description: The Analytics API from Userpilot — 15 operation(s) for analytics.
  name: Userpilot Analytics API
  slug: userpilot-analytics-api
- baseURL: https://analytex.userpilot.io/v1
  baseurl_source: declared
  description: The Background Jobs API from Userpilot — 2 operation(s) for background jobs.
  name: Userpilot Background Jobs API
  slug: userpilot-background-jobs-api
- baseURL: https://analytex.userpilot.io/v1
  baseurl_source: declared
  description: The Companies API from Userpilot — 2 operation(s) for companies.
  name: Userpilot Companies API
  slug: userpilot-companies-api
- baseURL: https://analytex.userpilot.io/v1
  baseurl_source: declared
  description: The Imports API from Userpilot — 1 operation(s) for imports.
  name: Userpilot Imports API
  slug: userpilot-imports-api
- baseURL: https://analytex.userpilot.io/v1
  baseurl_source: declared
  description: The Track API from Userpilot — 1 operation(s) for track.
  name: Userpilot Track API
  slug: userpilot-track-api
- baseURL: https://analytex.userpilot.io/v1
  baseurl_source: declared
  description: The Realtime API from Userpilot — 2 operation(s) for realtime.
  name: Userpilot Realtime API
  slug: userpilot-realtime-api
artifact_total: 42
collections:
- collection_type: open
  name: Userpilot API
  slug: open-userpilot-analytex
- collection_type: open
  name: Userpilot Analytics API
  slug: open-userpilot-analytics-api
- collection_type: open
  name: Userpilot API
  slug: open-userpilot-appex
- collection_type: open
  name: Userpilot Analytics Background Jobs API
  slug: open-userpilot-background-jobs-api
- collection_type: open
  name: Userpilot Analytics Companies API
  slug: open-userpilot-companies-api
- collection_type: open
  name: Userpilot Analytics Imports API
  slug: open-userpilot-imports-api
- collection_type: open
  name: Userpilot Analytics Real-time API
  slug: open-userpilot-real-time-api
- collection_type: open
  name: Userpilot Analytics Track API
  slug: open-userpilot-track-api
- collection_type: open
  name: Userpilot API
  slug: open-userpilot
common:
- group: other
  href: https://artifacts.apis.io/userpilot/capabilities/userpilot-capability-edges.yml
  title: Userpilot Business Capability Map
  type: CapabilityMap
  url: capabilities/userpilot-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/userpilot/agentic-access/userpilot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/userpilot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/userpilot/security/userpilot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/userpilot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/userpilot/security/userpilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/userpilot-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Userpilot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamuserpilot
- group: company
  title: ''
  type: Website
  url: https://userpilot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.userpilot.com/api-references/overview
- group: commercial
  href: https://artifacts.apis.io/userpilot/plans/userpilot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/userpilot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/userpilot/rate-limits/userpilot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/userpilot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/userpilot/finops/userpilot-finops.yml
  title: ''
  type: FinOps
  url: finops/userpilot-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://userpilot.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.userpilot.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://userpilot.com/blog/
- group: other
  href: https://artifacts.apis.io/userpilot/compliance/userpilot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/userpilot-compliance.yml
created: '2026-05-08'
description: Userpilot is a product growth platform for in-app onboarding, user engagement, surveys, and product analytics — without code.
examples:
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsbanners Example
  slug: userpilot-get-apiv1analyticsexportslookupsbanners-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupschecklists Example
  slug: userpilot-get-apiv1analyticsexportslookupschecklists-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupscompany Properties Example
  slug: userpilot-get-apiv1analyticsexportslookupscompany-properties-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsembeds Example
  slug: userpilot-get-apiv1analyticsexportslookupsembeds-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsevents Properties Example
  slug: userpilot-get-apiv1analyticsexportslookupsevents-properties-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsfeatures Events Example
  slug: userpilot-get-apiv1analyticsexportslookupsfeatures-events-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsflows Example
  slug: userpilot-get-apiv1analyticsexportslookupsflows-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsresource Center Modules Example
  slug: userpilot-get-apiv1analyticsexportslookupsresource-center-modules-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupssegments Example
  slug: userpilot-get-apiv1analyticsexportslookupssegments-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsspotlights Example
  slug: userpilot-get-apiv1analyticsexportslookupsspotlights-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupssurveys Example
  slug: userpilot-get-apiv1analyticsexportslookupssurveys-example
- key_count: 6
  name: Userpilot Get Apiv1Analyticsexportslookupsuser Properties Example
  slug: userpilot-get-apiv1analyticsexportslookupsuser-properties-example
- key_count: 6
  name: Userpilot Post V1Companiesbulk Identify Example
  slug: userpilot-post-v1companiesbulk-identify-example
- key_count: 6
  name: Userpilot Post V1Companiesidentify Example
  slug: userpilot-post-v1companiesidentify-example
- key_count: 6
  name: Userpilot Post V1Imports Example
  slug: userpilot-post-v1imports-example
- key_count: 6
  name: Userpilot Post V1Track Example
  slug: userpilot-post-v1track-example
- key_count: 6
  name: Userpilot Post V1Usersbulk Identify Example
  slug: userpilot-post-v1usersbulk-identify-example
finops:
- has_sources: true
  method: generated
  name: Userpilot Finops
  primary_unit: ''
  service_category: Product
  slug: userpilot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/userpilot.png
json_schemas:
- name: ErrorResponse
  property_count: 1
  slug: userpilot-errorresponse
json_structures:
- name: Userpilot Structure
  property_count: 0
  slug: userpilot-structure
layout: provider
mcp_servers:
- description: Remote MCP server at docs.userpilot.com over HTTP.
  name: Userpilot MCP Server
  slug: userpilot
modified: '2026-05-19'
name: Userpilot
nav: Providers
network: true
overview: 'Userpilot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Background Jobs API, Companies API, and 3 more. Tagged areas include Product, Onboarding, In-App Guidance, Analytics, and Customer Success.


  The Userpilot catalog on APIs.io includes 1 Spectral governance ruleset.


  Userpilot''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Userpilot Plans Pricing
  plan_count: 1
  slug: userpilot-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Userpilot Rate Limits
  slug: userpilot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Userpilot — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: userpilot-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.42
  coverage:
    artifact_dirs: 23
    catalog_earned: 39.3
    catalog_earned_first_party: 0.0
    catalog_gap: 75.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 47.9
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/userpilot/userpilot-2026-06-20T200701.png
security:
- kind: domain-security
  name: Userpilot Domain Security
  slug: userpilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Userpilot Trust Center
  slug: userpilot-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: userpilot
tags:
- Product
- Onboarding
- In-App Guidance
- Analytics
- Customer Success
website: https://userpilot.com/
---
