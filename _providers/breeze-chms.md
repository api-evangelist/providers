---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Breeze ChMS Agentic Access
  operation_count: 47
  slug: breeze-chms-agentic-access
  summary_line: 47 operations
api_count: 1
apis:
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Account summary and activity log.
  name: Breeze ChMS Account API
  slug: breeze-chms-account-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Check-in / check-out attendance and eligibility.
  name: Breeze ChMS Attendance API
  slug: breeze-chms-attendance-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Events, calendars, and locations.
  name: Breeze ChMS Events API
  slug: breeze-chms-events-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Forms, form fields, and form entries.
  name: Breeze ChMS Forms API
  slug: breeze-chms-forms-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Contribution funds.
  name: Breeze ChMS Funds API
  slug: breeze-chms-funds-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Contributions (giving records).
  name: Breeze ChMS Giving API
  slug: breeze-chms-giving-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Members, contacts, custom profile fields, and families.
  name: Breeze ChMS People API
  slug: breeze-chms-people-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Pledge campaigns and pledges.
  name: Breeze ChMS Pledges API
  slug: breeze-chms-pledges-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Tags, tag folders, and tag assignment.
  name: Breeze ChMS Tags API
  slug: breeze-chms-tags-api
- baseURL: https://{subdomain}.breezechms.com/api
  baseurl_source: declared
  description: Volunteers and volunteer roles for events.
  name: Breeze ChMS Volunteers API
  slug: breeze-chms-volunteers-api
artifact_total: 28
collections:
- collection_type: open
  name: Breeze ChMS Account API
  slug: open-breeze-chms-account-api
- collection_type: open
  name: Breeze ChMS Account Attendance API
  slug: open-breeze-chms-attendance-api
- collection_type: open
  name: Breeze ChMS Account Events API
  slug: open-breeze-chms-events-api
- collection_type: open
  name: Breeze ChMS Account Forms API
  slug: open-breeze-chms-forms-api
- collection_type: open
  name: Breeze ChMS Account Funds API
  slug: open-breeze-chms-funds-api
- collection_type: open
  name: Breeze ChMS Account Giving API
  slug: open-breeze-chms-giving-api
- collection_type: open
  name: Breeze ChMS Account People API
  slug: open-breeze-chms-people-api
- collection_type: open
  name: Breeze ChMS Account Pledges API
  slug: open-breeze-chms-pledges-api
- collection_type: open
  name: Breeze ChMS Account Tags API
  slug: open-breeze-chms-tags-api
- collection_type: open
  name: Breeze ChMS Account Volunteers API
  slug: open-breeze-chms-volunteers-api
- collection_type: open
  name: Breeze ChMS API
  slug: open-breeze-chms
common:
- group: agent
  href: https://artifacts.apis.io/breeze-chms/agentic-access/breeze-chms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/breeze-chms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/breeze-chms/security/breeze-chms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breeze-chms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/breeze-chms/authentication/breeze-chms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/breeze-chms-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/breeze-chms
- group: company
  title: ''
  type: Website
  url: https://www.breezechms.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.breezechms.com/api
- group: commercial
  href: https://artifacts.apis.io/breeze-chms/plans/breeze-chms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/breeze-chms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/breeze-chms/rate-limits/breeze-chms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/breeze-chms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/breeze-chms/finops/breeze-chms-finops.yml
  title: ''
  type: FinOps
  url: finops/breeze-chms-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://get.tithe.ly/blog/rss.xml
created: '2026-07-03'
description: Breeze ChMS is church management software (breezechms.com) for small and mid-sized churches, covering people/membership, tags and groups, events and calendars, check-ins and attendance, online and text giving, funds, pledge campaigns, custom forms, and volunteer scheduling. Breeze publishes a documented REST API scoped to each church subdomain (https://{subdomain}.breezechms.com/api), authenticated with an account API key sent in the Api-Key HTTP header. All API operations are HTTP GET requests with query-string parameters, and the API is rate limited to roughly 20 requests per minute.
finops:
- has_sources: true
  method: generated
  name: Breeze ChMS Finops
  primary_unit: ''
  service_category: Church Management Software (SaaS)
  slug: breeze-chms-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/breeze-chms.png
layout: provider
modified: '2026-07-03'
name: Breeze ChMS
nav: Providers
network: true
overview: 'Breeze ChMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Attendance API, Events API, and 7 more. Tagged areas include Church Management, ChMS, Non-Profit, Giving, and Membership.


  The Breeze ChMS catalog on APIs.io includes 1 Spectral governance ruleset.


  Breeze ChMS''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Breeze ChMS Plans Pricing
  plan_count: 2
  slug: breeze-chms-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Breeze ChMS Rate Limits
  slug: breeze-chms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Breeze ChMS API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: breeze-chms-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 28.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.1
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/breeze-chms/breeze-chms-2026-07-25T203746.png
security:
- kind: authentication
  name: Breeze ChMS Authentication
  slug: breeze-chms-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Breeze ChMS Domain Security
  slug: breeze-chms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: breeze-chms
tags:
- Church Management
- ChMS
- Non-Profit
- Giving
- Membership
- Event
- Faith
website: https://www.breezechms.com
---
