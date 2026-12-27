---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST Affiliate API exposing the Udemy course catalog for course discovery and search by category, subcategory, price, language, and keyword. Authentication uses a base64-encoded HTTP Basic header deri
  name: Udemy Affiliate API
  slug: affiliate-api
- description: REST Instructor API providing programmatic access to instructor-owned courses, students, revenue reports, and course resources. Authentication uses bearer tokens scoped to instructor accounts.
  name: Udemy Instructor API
  slug: instructor-api
- description: REST API for Udemy Business customers to programmatically manage users, groups, course assignments, learning activity, and reporting for their enterprise learning environment.
  name: Udemy Business API
  slug: business-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/udemy/security/udemy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/udemy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/udemy/security/udemy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udemy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/udemy
- group: company
  title: ''
  type: Website
  url: https://www.udemy.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.udemy.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://business.udemy.com/request-demo/
- group: start
  title: ''
  type: Signup
  url: https://www.udemy.com/join/signup-popup/
- group: other
  title: ''
  type: Affiliate Program
  url: https://www.udemy.com/affiliate/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.udemy.com/terms/api/
- group: operate
  title: ''
  type: Support
  url: https://support.udemy.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/udemy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/udemy-engineering
created: '2026-05-11'
description: Udemy is a global online learning marketplace offering tens of thousands of on-demand video courses across business, technology, design, and personal development, alongside Udemy Business, an enterprise learning subscription for workforce skills development. Udemy exposes REST APIs including the Affiliate API for course discovery and the Instructor API for instructor resources, both using bearer token authentication over HTTPS with JSON-formatted responses.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/udemy.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.udemy.com over HTTP.
  name: Udemy MCP Server
  slug: udemy
modified: '2026-05-11'
name: Udemy
nav: Providers
network: true
overview: 'Udemy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Learning, Education, Courses, Corporate Training, and Workforce Development.


  Udemy''s developer surface includes documentation, pricing, signup flow, support, engineering blog, and 7 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.4
      score: 11.7
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 80.0
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/udemy/udemy-2026-06-20T195955.png
security:
- kind: domain-security
  name: Udemy Domain Security
  slug: udemy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Udemy Trust Center
  slug: udemy-trust-center
  summary_line: SOC 2, ISO 27001
slug: udemy
tags:
- E-Learning
- Education
- Courses
- Corporate Training
- Workforce Development
website: https://www.udemy.com
---
