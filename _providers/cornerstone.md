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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Synchronize employee records and organizational unit (OU) structures between external systems and Cornerstone. Supports create, read, update, and deactivate operations for users and organizational hie
  name: Cornerstone Employee and OU API
  slug: cornerstone-employee-and-ou-api
- description: Programmatically assign training courses to user transcripts asynchronously. Track assignment status and search for existing assignments across the enterprise.
  name: Cornerstone Learning Assignment API
  slug: cornerstone-learning-assignment-api
- description: Manage the full recruiting lifecycle including job requisitions, candidate profiles, applications, and offer management. Supports applicant tracking system (ATS) integrations.
  name: Cornerstone Recruiting API
  slug: cornerstone-recruiting-api
- description: Access workforce analytics and reporting data using an OData-compatible interface with server-driven paging. Supports BI tool integrations including Power BI.
  name: Cornerstone Reporting API
  slug: cornerstone-reporting-api
- description: Reliably import large volumes of data into Cornerstone either as a one-time load or recurring system-to-system synchronization. Supports asynchronous job submission, status tracking, and error reporti
  name: Cornerstone Bulk API
  slug: cornerstone-bulk-api
- description: Access and manage performance review cycles, goals, competencies, ratings, and succession planning data for enterprise workforce development workflows.
  name: Cornerstone Performance API
  slug: cornerstone-performance-api
- description: Subscribe to near real-time HTTP event notifications for critical Cornerstone business events including learner enrollment, course completion, candidate creation, account creation, and session attenda
  name: Cornerstone Webhooks
  slug: cornerstone-webhooks
artifact_total: 12
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cornerstoneondemand.com/company/news-room/news/
- group: auth
  href: https://artifacts.apis.io/cornerstone/security/cornerstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cornerstone-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://csod.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://csod.dev/guides/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://csod.dev/guides/getting-started/authentication.html
- group: operate
  title: ''
  type: RateLimits
  url: https://csod.dev/guides/getting-started/throttling.html
- group: operate
  title: ''
  type: Status
  url: https://status.csod.com/
- group: docs
  title: ''
  type: HelpDocumentation
  url: https://help.csod.com/help/csod_0/Content/User/Edge/Overview_Topics_-_Edge/APIs_Overview.htm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cornerstoneondemand
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.csod.com/
- group: company
  title: ''
  type: Website
  url: https://www.cornerstoneondemand.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.cornerstoneondemand.com/platform/extend-integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cornerstoneondemand.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cornerstoneondemand.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.cornerstoneondemand.com/company/security
- group: commercial
  href: https://artifacts.apis.io/cornerstone/plans/cornerstone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cornerstone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cornerstone/rate-limits/cornerstone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cornerstone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cornerstone/finops/cornerstone-finops.yml
  title: ''
  type: FinOps
  url: finops/cornerstone-finops.yml
- group: other
  href: https://artifacts.apis.io/cornerstone/privacy/cornerstone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cornerstone-privacy-policy.yml
created: '2026-06-13'
description: Cornerstone OnDemand is an enterprise talent management platform offering REST APIs for learning management, performance reviews, succession planning, recruiting, and workforce analytics. The APIs are RESTful, support OAuth 2.0 Client Credentials authentication, and return JSON (with some XML support). Developers can integrate with modules including Core HR, Learning, Performance, Recruiting, Reporting, Bulk data import, Connectors, and Webhooks through the Cornerstone Developer Portal at csod.dev.
finops:
- has_sources: false
  method: generated
  name: Cornerstone OnDemand Finops
  primary_unit: ''
  service_category: ''
  slug: cornerstone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cornerstone.png
jsonld:
- class_count: 45
  name: Cornerstone Context
  property_count: 8
  slug: cornerstone-context
layout: provider
modified: '2026-10-06'
name: Cornerstone OnDemand
nav: Providers
network: true
overview: 'Cornerstone OnDemand is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Talent Management, LMS, Performance Management, Recruiting, and Human Resources.


  The Cornerstone OnDemand catalog on APIs.io includes 1 JSON-LD context.


  Cornerstone OnDemand''s developer surface includes engineering blog, developer portal, documentation, authentication, status page, and 14 more developer resources.'
plans:
- name: Cornerstone OnDemand Plans Pricing
  plan_count: 5
  slug: cornerstone-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Cornerstone OnDemand Rate Limits
  slug: cornerstone-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 24.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 14.3
  previous_composite: 25.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cornerstone/cornerstone-2026-06-20T175031.png
security:
- kind: domain-security
  name: Cornerstone OnDemand Domain Security
  slug: cornerstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cornerstone
tags:
- Talent Management
- LMS
- Performance Management
- Recruiting
- Human Resources
- Workforce Analytics
- Succession Planning
- Enterprise
website: https://www.cornerstoneondemand.com/
---
