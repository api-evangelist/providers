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
    dry_run_mode: true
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Email on Acid Agentic Access
  operation_count: 23
  slug: email-on-acid-agentic-access
  summary_line: 23 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.emailonacid.com/v5
  baseurl_source: declared
  description: Verify API credentials
  name: Email on Acid Authentication API
  slug: email-on-acid-authentication-api
- baseURL: https://api.emailonacid.com/v5
  baseurl_source: declared
  description: Manage email client lists and defaults for testing
  name: Email on Acid Email Clients API
  slug: email-on-acid-email-clients-api
- baseURL: https://api.emailonacid.com/v5
  baseurl_source: declared
  description: Create and manage email rendering tests
  name: Email on Acid Email Testing API
  slug: email-on-acid-email-testing-api
- baseURL: https://api.emailonacid.com/v5
  baseurl_source: declared
  description: Standalone spam filter analysis and seed list management
  name: Email on Acid Spam Testing API
  slug: email-on-acid-spam-testing-api
artifact_total: 24
collections:
- collection_type: open
  name: Email on Acid Authentication API
  slug: open-email-on-acid-authentication-api
- collection_type: open
  name: Email on Acid Authentication Email Clients API
  slug: open-email-on-acid-email-clients-api
- collection_type: open
  name: Email on Acid Authentication Email Testing API
  slug: open-email-on-acid-email-testing-api
- collection_type: open
  name: Email on Acid Authentication Spam Testing API
  slug: open-email-on-acid-spam-testing-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/email-on-acid/overview
- group: agent
  href: https://artifacts.apis.io/email-on-acid/agentic-access/email-on-acid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/email-on-acid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/email-on-acid/security/email-on-acid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/email-on-acid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/email-on-acid/security/email-on-acid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/email-on-acid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/email-on-acid/authentication/email-on-acid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/email-on-acid-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.emailonacid.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.emailonacid.com/docs/latest
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/emailonacid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/email-on-acid
- group: company
  title: ''
  type: Blog
  url: https://www.emailonacid.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emailonacid.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emailonacid.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/EmailOnAcid
- group: commercial
  href: https://artifacts.apis.io/email-on-acid/plans/email-on-acid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/email-on-acid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/email-on-acid/rate-limits/email-on-acid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/email-on-acid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/email-on-acid/finops/email-on-acid-finops.yml
  title: ''
  type: FinOps
  url: finops/email-on-acid-finops.yml
- group: other
  href: https://artifacts.apis.io/email-on-acid/compliance/email-on-acid-compliance.yml
  title: ''
  type: Attestations
  url: compliance/email-on-acid-compliance.yml
created: '2026-06-13'
description: Email on Acid (now branded as Mailgun Inspect) is an email testing and pre-deployment quality assurance platform with a REST API for rendering email previews across 100+ email clients and devices, checking accessibility compliance (WCAG 2.2), validating HTML/CSS compatibility, running spam filter analysis, and automating pre-send email testing workflows via HTTP Basic Authentication.
examples:
- key_count: 7
  name: Create Email Test
  slug: create-email-test
- key_count: 6
  name: Create Spam Test
  slug: create-spam-test
- key_count: 4
  name: Email Test Response
  slug: email-test-response
- key_count: 3
  name: Email Test Results
  slug: email-test-results
finops:
- has_sources: false
  method: generated
  name: Email on Acid Finops
  primary_unit: ''
  service_category: ''
  slug: email-on-acid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/email-on-acid.png
json_schemas:
- name: CreateEmailTestRequest
  property_count: 13
  slug: email-test-request
- name: EmailTestResult
  property_count: 0
  slug: email-test-response
- name: CreateSpamTestRequest
  property_count: 12
  slug: spam-test-request
jsonld:
- class_count: 9
  name: Email On Acid Context
  property_count: 46
  slug: email-on-acid-context
layout: provider
modified: '2026-06-13'
name: Email on Acid
nav: Providers
network: true
overview: 'Email on Acid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Email Clients API, Email Testing API, and 1 more. Tagged areas include Email Testing, Email Previews, Email Client, Spam Testing, and Accessibility.


  The Email on Acid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Email on Acid''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Email on Acid Plans Pricing
  plan_count: 3
  slug: email-on-acid-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Email on Acid Rate Limits
  slug: email-on-acid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Email on Acid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: email-on-acid-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 67.0
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/email-on-acid/email-on-acid-2026-06-20T180618.png
security:
- kind: authentication
  name: Email on Acid Authentication
  slug: email-on-acid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Email on Acid Domain Security
  slug: email-on-acid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Email on Acid Trust Center
  slug: email-on-acid-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: email-on-acid
tags:
- Email Testing
- Email Previews
- Email Client
- Spam Testing
- Accessibility
- HTML Validation
- Email Quality Assurance
- Pre-Deployment Testing
website: https://www.emailonacid.com
---
