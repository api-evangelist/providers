---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'GraphQL API to Woolf''s Academic Management System (AMS) for colleges: query the college, courses, course students, students, degree progress, resources, activities, async jobs and webhooks; and mutate'
  name: Woolf API
  slug: woolf-api
- description: JavaScript SDK (Airlock) loaded in a college LMS, from the sdk.woolf.university CDN or the @woolfuniversity/sdk npm package, that authenticates each user with a JWT user token and tracks resource cons
  name: Woolf SDK
  slug: woolf-sdk
artifact_total: 8
asyncapis:
- description: ''
  name: Woolf Webhooks
  slug: woolf-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/woolf/well-known/woolf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/woolf-well-known.yml
- group: operate
  href: https://artifacts.apis.io/woolf/rate-limits/woolf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/woolf-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/woolf/asyncapi/woolf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/woolf-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/woolf/changelog/woolf-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/woolf-changelog.yml
- group: design
  href: https://artifacts.apis.io/woolf/conventions/woolf-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/woolf-conventions.yml
- group: design
  href: https://artifacts.apis.io/woolf/conventions/woolf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/woolf-conventions.yml
- group: start
  href: https://artifacts.apis.io/woolf/sandbox/woolf-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/woolf-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.woolf.university/
- group: auth
  href: https://artifacts.apis.io/woolf/authentication/woolf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/woolf-authentication.yml
- group: design
  href: https://artifacts.apis.io/woolf/lifecycle/woolf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/woolf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/woolf/errors/woolf-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/woolf-error-codes.yml
- group: design
  href: https://artifacts.apis.io/woolf/conformance/woolf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/woolf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/woolf/llms/woolf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/woolf-llms.txt
- group: other
  href: https://artifacts.apis.io/woolf/hosts/woolf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/woolf-hosts.yml
- group: build
  href: https://artifacts.apis.io/woolf/integrations/woolf-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/woolf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/woolf/vendors/woolf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/woolf-vendors.yml
- group: build
  href: https://artifacts.apis.io/woolf/packages/woolf-packages.yml
  title: ''
  type: SDKs
  url: packages/woolf-packages.yml
- group: build
  href: https://artifacts.apis.io/woolf/packages/woolf-packages.yml
  title: ''
  type: Packages
  url: packages/woolf-packages.yml
- group: company
  title: ''
  type: Website
  url: https://woolf.university/
- group: docs
  title: ''
  type: Documentation
  url: https://woolf.education/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://woolf.education/help/getting-started-for-developers
- group: docs
  title: ''
  type: APIReference
  url: https://woolf.education/help/woolf-api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://woolf.education/help/getting-started-for-developers
- group: operate
  title: ''
  type: Support
  url: https://woolf.university/help
- group: start
  title: ''
  type: Login
  url: https://ams.woolf.university/sign-in
- group: company
  title: ''
  type: Newsroom
  url: https://woolf.university/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://woolf.education/help/may-2026-updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WoolfUniversity
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://woolf.university/regulation/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://woolf.university/regulation/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://woolf.education/regulation/privacy
- group: auth
  href: https://artifacts.apis.io/woolf/security/woolf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/woolf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/woolf/security/woolf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woolf-domain-security.yml
created: '2026-12-24'
description: Woolf is a globally accredited, collegiate higher education institution, accredited by the Malta Further and Higher Education Authority (MFHEA), that awards online BSc, MA, MBA, MSc, PhD and DBA degrees through member colleges operating under its central academic governance. Its Academic Management System (AMS) is exposed to colleges through the Woolf API, a GraphQL API for managing students, degrees, courses, resources, grades, attendance, submissions and webhooks, alongside a JavaScript SDK (Airlock) that tracks student activity inside a college's LMS for accreditation and compliance.
image: https://woolf.education/images/webflow/68ac357bc4aa936f293e7d32/68dec8059bbd9ff5fede03ce_Frame%201410083871.png
layout: provider
modified: '2026-12-24'
name: Woolf
nav: Providers
network: true
overview: 'Woolf is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Higher Education, Accreditation, and EdTech.


  The Woolf catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Woolf''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 26 more developer resources.'
plans:
- name: Woolf Plans Pricing
  plan_count: 0
  slug: woolf-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Woolf Rate Limits
  slug: woolf-rate-limits
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 18.4
      score: 28.1
      weight: 0.15
    base: 52.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 51.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Woolf Authentication
  slug: woolf-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Woolf Domain Security
  slug: woolf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Woolf Trust Center
  slug: woolf-trust-center
  summary_line: SOC 2
slug: woolf
tags:
- Company
- Education
- Higher Education
- Accreditation
- EdTech
- GraphQL
- LMS
- Webhook
website: https://woolf.university/
---
