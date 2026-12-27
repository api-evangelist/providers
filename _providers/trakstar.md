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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Trakstar Agentic Access
  operation_count: 34
  slug: trakstar-agentic-access
  summary_line: 34 operations · 12 acting
api_count: 2
apis:
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Authentication and SSO operations
  name: Trakstar Auth API
  slug: trakstar-auth-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage messages sent to candidates
  name: Trakstar Candidate Messages API
  slug: trakstar-candidate-messages-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage job candidates
  name: Trakstar Candidates API
  slug: trakstar-candidates-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage course enrollment and information
  name: Trakstar Courses API
  slug: trakstar-courses-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage candidate evaluations
  name: Trakstar Evaluations API
  slug: trakstar-evaluations-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage user groups
  name: Trakstar Groups API
  slug: trakstar-groups-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage internal notes on candidates
  name: Trakstar Internal Notes API
  slug: trakstar-internal-notes-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage candidate interviews
  name: Trakstar Interviews API
  slug: trakstar-interviews-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage job openings / positions
  name: Trakstar Openings API
  slug: trakstar-openings-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage candidate reviews
  name: Trakstar Reviews API
  slug: trakstar-reviews-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage to-do items
  name: Trakstar To-Dos API
  slug: trakstar-to-dos-api
- baseURL: https://companyname.hire.trakstar.com/api/v1/
  baseurl_source: declared
  description: Manage user accounts
  name: Trakstar Users API
  slug: trakstar-users-api
artifact_total: 40
collections:
- collection_type: open
  name: Trakstar Hire Auth API
  slug: open-trakstar-auth-api
- collection_type: open
  name: Trakstar Hire Auth Candidate Messages API
  slug: open-trakstar-candidate-messages-api
- collection_type: open
  name: Trakstar Hire Auth Candidates API
  slug: open-trakstar-candidates-api
- collection_type: open
  name: Trakstar Hire Auth Courses API
  slug: open-trakstar-courses-api
- collection_type: open
  name: Trakstar Hire Auth Evaluations API
  slug: open-trakstar-evaluations-api
- collection_type: open
  name: Trakstar Hire Auth Groups API
  slug: open-trakstar-groups-api
- collection_type: open
  name: Trakstar Hire Auth Internal Notes API
  slug: open-trakstar-internal-notes-api
- collection_type: open
  name: Trakstar Hire Auth Interviews API
  slug: open-trakstar-interviews-api
- collection_type: open
  name: Trakstar Hire Auth Openings API
  slug: open-trakstar-openings-api
- collection_type: open
  name: Trakstar Hire Auth To-Dos API
  slug: open-trakstar-to-dos-api
- collection_type: open
  name: Trakstar Hire Auth Users API
  slug: open-trakstar-users-api
common:
- group: other
  href: https://artifacts.apis.io/trakstar/capabilities/trakstar-capability-edges.yml
  title: Trakstar Business Capability Map
  type: CapabilityMap
  url: capabilities/trakstar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trakstar/agentic-access/trakstar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trakstar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trakstar/security/trakstar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trakstar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trakstar/security/trakstar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trakstar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trakstar/authentication/trakstar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trakstar-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.trakstar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.recruiterbox.com/reference/introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/promantek
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trakstar
- group: company
  title: ''
  type: Blog
  url: https://www.trakstar.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trakstar.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hire.trakstar.com/
- group: other
  title: ''
  type: X
  url: https://x.com/trakstar_hr
- group: commercial
  href: https://artifacts.apis.io/trakstar/plans/trakstar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trakstar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trakstar/rate-limits/trakstar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trakstar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trakstar/finops/trakstar-finops.yml
  title: ''
  type: FinOps
  url: finops/trakstar-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/trakstar/refs/heads/main/vocabulary/trakstar-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/trakstar/refs/heads/main/json-ld/trakstar-context.jsonld
created: '2026-06-13'
description: Trakstar is an HR performance and talent management platform serving over 3,000 companies with integrated tools for performance appraisals, goal alignment, 360-degree feedback, and employee development tracking. The platform comprises four core products — Hire (applicant tracking), Learn (learning management), Perform (performance management), and Insights (workforce analytics) — each exposing its own REST API. Trakstar Hire offers a v2 REST API for managing openings, candidates, interviews, evaluations, and reviews using API key authentication. Trakstar Learn provides a REST API for user account management, group assignments, course enrollment, and reporting. Acquired by Mitratech in April 2023, Trakstar is SOC 2, GDPR, and CCPA compliant and supports seamless integrations with HRIS, SSO, and communications applications.
examples:
- key_count: 10
  name: Trakstar Hire Candidate Example
  slug: trakstar-hire-candidate-example
- key_count: 8
  name: Trakstar Hire Opening Example
  slug: trakstar-hire-opening-example
- key_count: 6
  name: Trakstar Learn Add Users Example
  slug: trakstar-learn-add-users-example
- key_count: 13
  name: Trakstar Learn User Example
  slug: trakstar-learn-user-example
finops:
- has_sources: false
  method: generated
  name: Trakstar Finops
  primary_unit: ''
  service_category: ''
  slug: trakstar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trakstar.png
json_schemas:
- name: Trakstar Hire Candidate
  property_count: 10
  slug: trakstar-candidate
- name: Trakstar Learn Group
  property_count: 4
  slug: trakstar-group
- name: Trakstar Hire Opening
  property_count: 8
  slug: trakstar-opening
- name: Trakstar Learn User
  property_count: 22
  slug: trakstar-user
jsonld:
- class_count: 2
  name: Trakstar Context
  property_count: 55
  slug: trakstar-context
layout: provider
modified: '2026-06-13'
name: Trakstar
nav: Providers
network: true
overview: 'Trakstar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Candidate Messages API, Candidates API, and 9 more. Tagged areas include Human Resources, Performance Management, Talent Management, Applicant Tracking, and LMS.


  The Trakstar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trakstar''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Trakstar Plans Pricing
  plan_count: 4
  slug: trakstar-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Trakstar Rate Limits
  slug: trakstar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trakstar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trakstar-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 18.4
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 64.4
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trakstar/trakstar-2026-06-20T195534.png
security:
- kind: authentication
  name: Trakstar Authentication
  slug: trakstar-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Trakstar Domain Security
  slug: trakstar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trakstar Trust Center
  slug: trakstar-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: trakstar
tags:
- Human Resources
- Performance Management
- Talent Management
- Applicant Tracking
- LMS
- 360 Feedback
- Goal Management
- Employee Development
- Performance Appraisal
website: https://www.trakstar.com/
---
