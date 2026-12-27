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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Submittable Agentic Access
  operation_count: 19
  slug: submittable-agentic-access
  summary_line: 19 operations · 5 acting
api_count: 1
apis:
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Routing of submissions to reviewers.
  name: Submittable Assignments API
  slug: submittable-assignments-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Form-field responses captured on submissions.
  name: Submittable Entries API
  slug: submittable-entries-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Budgets and grant distributions.
  name: Submittable Funds API
  slug: submittable-funds-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Tags used to categorize submissions.
  name: Submittable Labels API
  slug: submittable-labels-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Message attachments.
  name: Submittable Messaging API
  slug: submittable-messaging-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Payment records.
  name: Submittable Payments API
  slug: submittable-payments-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: The forms/programs people apply through.
  name: Submittable Projects API
  slug: submittable-projects-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Applications and entries sent to your projects.
  name: Submittable Submissions API
  slug: submittable-submissions-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Organization team members and reviewers.
  name: Submittable Teams API
  slug: submittable-teams-api
- baseURL: https://submittable-api.submittable.com/v4
  baseurl_source: declared
  description: Submitters - the people who send submissions.
  name: Submittable Users API
  slug: submittable-users-api
artifact_total: 29
collections:
- collection_type: open
  name: Submittable Assignments API
  slug: open-submittable-assignments-api
- collection_type: open
  name: Submittable Assignments Entries API
  slug: open-submittable-entries-api
- collection_type: open
  name: Submittable Assignments Funds API
  slug: open-submittable-funds-api
- collection_type: open
  name: Submittable Assignments Labels API
  slug: open-submittable-labels-api
- collection_type: open
  name: Submittable Assignments Messaging API
  slug: open-submittable-messaging-api
- collection_type: open
  name: Submittable Assignments Payments API
  slug: open-submittable-payments-api
- collection_type: open
  name: Submittable Assignments Projects API
  slug: open-submittable-projects-api
- collection_type: open
  name: Submittable Assignments Submissions API
  slug: open-submittable-submissions-api
- collection_type: open
  name: Submittable Assignments Teams API
  slug: open-submittable-teams-api
- collection_type: open
  name: Submittable Assignments Users API
  slug: open-submittable-users-api
- collection_type: open
  name: Submittable API (v4)
  slug: open-submittable
common:
- group: company
  title: ''
  type: Blog
  url: https://www.submittable.com/blog
- group: agent
  href: https://artifacts.apis.io/submittable/agentic-access/submittable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/submittable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/submittable/security/submittable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/submittable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/submittable/security/submittable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/submittable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/submittable/authentication/submittable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/submittable-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/submittable
- group: company
  title: ''
  type: Website
  url: https://www.submittable.com
- group: docs
  title: ''
  type: Documentation
  url: https://submittable-api.submittable.com/docs/v4/index.html
- group: docs
  title: ''
  type: SupportDocumentation
  url: https://submittable.help/en/collections/1728753-integrations-api
- group: commercial
  href: https://artifacts.apis.io/submittable/plans/submittable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/submittable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/submittable/rate-limits/submittable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/submittable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/submittable/finops/submittable-finops.yml
  title: ''
  type: FinOps
  url: finops/submittable-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.submittable.com/pricing/
- group: other
  href: https://artifacts.apis.io/submittable/compliance/submittable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/submittable-compliance.yml
created: '2026-07-05'
description: Submittable is a submission management, grants, and applications platform used by foundations, nonprofits, corporations, and governments to collect, review, and manage forms, applications, submissions, and awards. Its public REST API (v4, base https://submittable-api.submittable.com) provides read-and-write, programmatic access to account data - submissions and their form-field entries, projects and forms, submitters (users), labels, review team members and assignments, funds and payment distributions, and message attachments. The API uses HTTP Basic Authentication (an account access token sent as the password) and is throttled at roughly 10 transactions per second and 10,000 transactions per hour. API access is enabled per account under More > Integrations > API Access, and Submittable pricing is quote-based (bundled Grant/Application Management and Corporate Social Responsibility products, plus Enterprise) via contact-sales.
finops:
- has_sources: true
  method: generated
  name: Submittable Finops
  primary_unit: ''
  service_category: Business Applications
  slug: submittable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/submittable.png
layout: provider
modified: '2026-10-06'
name: Submittable
nav: Providers
network: true
overview: 'Submittable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Assignments API, Entries API, Funds API, and 7 more. Tagged areas include Submission Management, Grants Management, Application, Forms, and Non-Profit.


  The Submittable catalog on APIs.io includes 1 Spectral governance ruleset.


  Submittable''s developer surface includes engineering blog, authentication, documentation, pricing, and 10 more developer resources.'
plans:
- name: Submittable Plans Pricing
  plan_count: 3
  slug: submittable-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Submittable Rate Limits
  slug: submittable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Submittable API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: submittable-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 33.0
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/submittable/submittable-2026-09-02T161056.png
security:
- kind: authentication
  name: Submittable Authentication
  slug: submittable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Submittable Domain Security
  slug: submittable-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Submittable Trust Center
  slug: submittable-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: submittable
tags:
- Submission Management
- Grants Management
- Application
- Forms
- Non-Profit
- Corporate Social Responsibility
- Workflows
website: https://www.submittable.com
---
