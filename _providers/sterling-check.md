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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Sterling Agentic Access
  operation_count: 15
  slug: sterling-check-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: OAuth2 token exchange using your Client ID and Client Secret.
  name: Sterling Authentication API
  slug: sterling-check-authentication-api
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: Candidate (subject) records that screenings are run against.
  name: Sterling Candidates API
  slug: sterling-check-candidates-api
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: Candidate invitations to complete consent and data collection.
  name: Sterling Invites API
  slug: sterling-check-invites-api
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: Screening packages (groups of screening products) available to your account.
  name: Sterling Packages API
  slug: sterling-check-packages-api
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: Results of completed screenings, with per-item statuses (PDF or HTML).
  name: Sterling Reports API
  slug: sterling-check-reports-api
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: Screening orders and their lifecycle, including recurring/continuous screening.
  name: Sterling Screenings API
  slug: sterling-check-screenings-api
- baseURL: https://api.sterlingcheck.app/v2
  baseurl_source: declared
  description: Real-time screening status callbacks.
  name: Sterling Webhooks API
  slug: sterling-check-webhooks-api
artifact_total: 23
collections:
- collection_type: open
  name: Sterling Authentication API
  slug: open-sterling-check-authentication-api
- collection_type: open
  name: Sterling Authentication Candidates API
  slug: open-sterling-check-candidates-api
- collection_type: open
  name: Sterling Authentication Invites API
  slug: open-sterling-check-invites-api
- collection_type: open
  name: Sterling Authentication Packages API
  slug: open-sterling-check-packages-api
- collection_type: open
  name: Sterling Authentication Reports API
  slug: open-sterling-check-reports-api
- collection_type: open
  name: Sterling Authentication Screenings API
  slug: open-sterling-check-screenings-api
- collection_type: open
  name: Sterling Authentication Webhooks API
  slug: open-sterling-check-webhooks-api
- collection_type: open
  name: Sterling API
  slug: open-sterling-check
common:
- group: other
  href: https://artifacts.apis.io/sterling-check/capabilities/sterling-check-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sterling-check-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sterling-check/agentic-access/sterling-check-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sterling-check-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sterling-check/security/sterling-check-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sterling-check-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sterling-check/authentication/sterling-check-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sterling-check-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sterling-check/scopes/sterling-check-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sterling-check-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sterlingcheck
- group: company
  title: ''
  type: Website
  url: https://www.sterlingcheck.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.sterlingcheck.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sterlingcheck.app/
- group: commercial
  href: https://artifacts.apis.io/sterling-check/plans/sterling-check-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sterling-check-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sterling-check/rate-limits/sterling-check-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sterling-check-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sterling-check/finops/sterling-check-finops.yml
  title: ''
  type: FinOps
  url: finops/sterling-check-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fadv.com/resources/news/
created: '2026-07-03'
description: Sterling (Sterling Check Corp) is a global background and identity screening provider offering criminal checks, employment and education verifications, drug and health screening, identity verification, and continuous (recurring) monitoring. The Sterling API is a documented RESTful, OAuth2-secured developer API that lets platforms, ATS/HRIS systems, and marketplaces initiate background checks, manage candidates and screening packages, retrieve results and reports (PDF/HTML), send candidate invites, and receive real-time status updates via webhook callbacks. Access is gated - developers request a Client ID and Client Secret per screening region (US, EMEA, Canada, or APAC) - and the docs are published via a Postman-hosted portal at apidocs.sterlingcheck.app with a developer portal at developer.sterlingcheck.app. Sterling was acquired by First Advantage Corporation for $2.2 billion, with the deal closing on October 31, 2024; Sterling now operates as "a First Advantage company."
finops:
- has_sources: true
  method: generated
  name: Sterling Finops
  primary_unit: ''
  service_category: Background and Identity Screening
  slug: sterling-check-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sterling-check.png
layout: provider
modified: '2026-07-03'
name: Sterling
nav: Providers
network: true
overview: 'Sterling publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Candidates API, Invites API, and 4 more. Tagged areas include Background Screening, Identity Verification, Background Checks, Human Resources, and Compliance.


  The Sterling catalog on APIs.io includes 1 Spectral governance ruleset.


  Sterling''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Sterling Plans Pricing
  plan_count: 3
  slug: sterling-check-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Sterling Rate Limits
  slug: sterling-check-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Sterling API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: sterling-check-rules
scopes:
- name: Sterling Scopes
  scope_count: 0
  slug: sterling-check-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 28.6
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
    base: 29.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 31.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/sterling-check/sterling-check-2026-09-02T160857.png
security:
- kind: authentication
  name: Sterling Authentication
  slug: sterling-check-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Sterling Domain Security
  slug: sterling-check-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sterling-check
tags:
- Background Screening
- Identity Verification
- Background Checks
- Human Resources
- Compliance
- Gated API
website: https://www.sterlingcheck.com
---
