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
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Accurate Background Agentic Access
  operation_count: 26
  slug: accurate-bg-agentic-access
  summary_line: 26 operations · 11 acting
api_count: 1
apis:
- description: Webhook event notifications configured in the Accurate developer portal deliver order and report status updates (for example when an order completes) to a consumer-hosted HTTPS endpoint, so integrator
  name: Accurate Webhooks
  slug: accurate-bg-webhooks-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Pass/fail decisioning on completed orders.
  name: Accurate Background Adjudication API
  slug: accurate-bg-adjudication-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Screening subjects that background checks are run against.
  name: Accurate Background Candidates API
  slug: accurate-bg-candidates-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Supporting documents attached to an order.
  name: Accurate Background Documents API
  slug: accurate-bg-documents-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Candidate-facing notifications.
  name: Accurate Background Notifications API
  slug: accurate-bg-notifications-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Background-check orders placed against a candidate.
  name: Accurate Background Orders API
  slug: accurate-bg-orders-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Screening packages available on an account.
  name: Accurate Background Packages API
  slug: accurate-bg-packages-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Completed screening results and reports.
  name: Accurate Background Reports API
  slug: accurate-bg-reports-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  conformant_ops: 0
  description: Connectivity and health checks.
  name: Accurate Background Utility API
  slug: accurate-bg-utility-api
- baseURL: https://api.accuratebackground.com/v3
  baseurl_source: declared
  description: Employment and education verification attempts.
  name: Accurate Background Verifications API
  slug: accurate-bg-verifications-api
artifact_total: 27
collections:
- collection_type: open
  name: Accurate Background Adjudication API
  slug: open-accurate-bg-adjudication-api
- collection_type: open
  name: Accurate Background Adjudication Candidates API
  slug: open-accurate-bg-candidates-api
- collection_type: open
  name: Accurate Background Adjudication Documents API
  slug: open-accurate-bg-documents-api
- collection_type: open
  name: Accurate Background Adjudication Notifications API
  slug: open-accurate-bg-notifications-api
- collection_type: open
  name: Accurate Background Adjudication Orders API
  slug: open-accurate-bg-orders-api
- collection_type: open
  name: Accurate Background Adjudication Packages API
  slug: open-accurate-bg-packages-api
- collection_type: open
  name: Accurate Background Adjudication Reports API
  slug: open-accurate-bg-reports-api
- collection_type: open
  name: Accurate Background Adjudication Utility API
  slug: open-accurate-bg-utility-api
- collection_type: open
  name: Accurate Background Adjudication Verifications API
  slug: open-accurate-bg-verifications-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.accurate.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.accurate.com/feed/
- group: other
  href: https://artifacts.apis.io/accurate-bg/capabilities/accurate-bg-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/accurate-bg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/accurate-bg/agentic-access/accurate-bg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accurate-bg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/accurate-bg/security/accurate-bg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accurate-bg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/accurate-bg/authentication/accurate-bg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accurate-bg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/accurate-bg/scopes/accurate-bg-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/accurate-bg-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accurate-background
- group: company
  title: ''
  type: Website
  url: https://www.accurate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.accuratebackground.com/
- group: docs
  title: ''
  type: APIReference
  url: https://accurate.readme.io/reference
- group: start
  title: ''
  type: SignUp
  url: https://developer.accuratebackground.com/
- group: commercial
  href: https://artifacts.apis.io/accurate-bg/plans/accurate-bg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accurate-bg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accurate-bg/rate-limits/accurate-bg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accurate-bg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accurate-bg/finops/accurate-bg-finops.yml
  title: ''
  type: FinOps
  url: finops/accurate-bg-finops.yml
created: '2026-07-03'
description: Accurate Background is an employment background screening and workforce compliance company. Its Accurate API (v3) lets HR platforms, ATS/HRIS vendors, and staffing tools embed background checks - criminal searches, SSN trace, employment and education verification, drug and health screening, driving records, identity/work authorization (Form I-9, E-Verify), and international screening - directly into their own applications. Integrators create candidates, order preset or custom screening packages, track order status and ETA, retrieve completed reports, adjudicate results, and receive status updates via webhooks. A free developer account and sandbox environment are available for testing; production access is provisioned under a screening services agreement.
finops:
- has_sources: true
  method: generated
  name: Accurate Background Finops
  primary_unit: ''
  service_category: Background Screening and Compliance
  slug: accurate-bg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accurate-bg.png
layout: provider
modified: '2026-10-06'
name: Accurate Background
nav: Providers
network: true
overview: 'Accurate Background publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Adjudication API, Candidates API, Documents API, and 7 more. Tagged areas include Background Checks, Employment Screening, Identity Verification, Compliance, and Human Resources.


  The Accurate Background catalog on APIs.io includes 1 Spectral governance ruleset.


  Accurate Background''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, and 10 more developer resources.'
plans:
- name: Accurate Background Plans Pricing
  plan_count: 3
  slug: accurate-bg-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Accurate Background Rate Limits
  slug: accurate-bg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Accurate Background API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: accurate-bg-rules
scopes:
- name: Accurate Background Scopes
  scope_count: 0
  slug: accurate-bg-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 18.8
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 31.0
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accurate-bg/accurate-bg-2026-07-25T181442.png
security:
- kind: authentication
  name: Accurate Background Authentication
  slug: accurate-bg-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Accurate Background Domain Security
  slug: accurate-bg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: accurate-bg
tags:
- Background Checks
- Employment Screening
- Identity Verification
- Compliance
- Human Resources
- Screening
website: https://www.accurate.com/
---
