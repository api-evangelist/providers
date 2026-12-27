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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Sterling Check Agentic Access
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
artifact_total: 35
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
- group: design
  href: https://artifacts.apis.io/sterling-check/conventions/sterling-check-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sterling-check-conventions.yml
- group: design
  href: https://artifacts.apis.io/sterling-check/rules/sterling-check-rules.yml
  title: ''
  type: Spectral
  url: rules/sterling-check-rules.yml
- group: design
  href: https://artifacts.apis.io/sterling-check/json-ld/sterling-check-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sterling-check-context.jsonld
- group: design
  href: https://artifacts.apis.io/sterling-check/vocabulary/sterling-check-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sterling-check-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sterling-check/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sterling-check/data-model/sterling-check-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sterling-check-data-model.yml
- group: design
  href: https://artifacts.apis.io/sterling-check/errors/sterling-check-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sterling-check-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sterling-check/conformance/sterling-check-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sterling-check-conformance.yml
- group: other
  href: https://artifacts.apis.io/sterling-check/hosts/sterling-check-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sterling-check-hosts.yml
- group: other
  href: https://artifacts.apis.io/sterling-check/vendors/sterling-check-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sterling-check-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.sterlingcheck.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sterlingcheck.com/about-sterling/news/
- group: start
  title: ''
  type: Login
  url: https://www.sterlingcheck.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.sterlingcheck.com/about-sterling/leadership/
- group: other
  href: https://artifacts.apis.io/sterling-check/capabilities/sterling-check-capability-edges.yml
  title: Sterling Business Capability Map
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
  name: Sterling Check Finops
  primary_unit: ''
  service_category: Background and Identity Screening
  slug: sterling-check-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sterling-check.png
json_schemas:
- name: CandidateCreate
  property_count: 8
  slug: sterling-check-candidate-create
- name: Candidate
  property_count: 10
  slug: sterling-check-candidate
- name: Invite
  property_count: 4
  slug: sterling-check-invite
- name: Package
  property_count: 5
  slug: sterling-check-package
- name: Report
  property_count: 4
  slug: sterling-check-report
- name: ScreeningCreate
  property_count: 6
  slug: sterling-check-screening-create
- name: Screening
  property_count: 10
  slug: sterling-check-screening
- name: WebhookSubscriptionCreate
  property_count: 2
  slug: sterling-check-webhook-subscription-create
- name: WebhookSubscription
  property_count: 4
  slug: sterling-check-webhook-subscription
jsonld:
- class_count: 14
  name: Sterling Check Context
  property_count: 42
  slug: sterling-check-context
layout: provider
modified: '2026-07-03'
name: Sterling Check
nav: Providers
network: true
overview: 'Sterling Check publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Sterling Authentication API, Sterling Candidates API, Sterling Invites API, and 4 more. Tagged areas include Background Screening, Identity Verification, Background Checks, Human Resources, and Compliance.


  The Sterling Check catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sterling Check''s developer surface includes authentication, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Sterling Check Plans Pricing
  plan_count: 3
  slug: sterling-check-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Sterling Check Rate Limits
  slug: sterling-check-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Sterling Check API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: sterling-check-rules
scopes:
- name: Sterling Check Scopes
  scope_count: 0
  slug: sterling-check-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 18.8
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.37
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 36.5
    discoverability: 69.6
    operational_transparency: 7.1
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sterling-check/sterling-check-2026-09-02T160857.png
security:
- kind: authentication
  name: Sterling Check Authentication
  slug: sterling-check-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Sterling Check Domain Security
  slug: sterling-check-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: sterling-check-candidate-onboarding
  slug: sterling-check-candidate-onboarding
  url: https://artifacts.apis.io/sterling-check/skills/sterling-check-candidate-onboarding.md
- name: sterling-check-screenings-workflow
  slug: sterling-check-screenings-workflow
  url: https://artifacts.apis.io/sterling-check/skills/sterling-check-screenings-workflow.md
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
