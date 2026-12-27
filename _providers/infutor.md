---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/infutor-plans-pricing.yml
  - authentication/infutor-authentication.yml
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Real-time GET query to authenticate a LeadiD token against an account code, confirming lead capture provenance. Credentials are passed as query parameters (lac account code, id LeadiD token).
  name: InfutorData Authentication API
  slug: infutordata-authentication-api
- description: 'Real-time GET query (SingleQuery) returning a lead audit object with authentication status, data-integrity checks, device/IP/frequency metrics, TCPA compliance data, consumer scoring, and demographic '
  name: InfutorData Intelligence / Lead Audit API
  slug: infutordata-intelligence-lead-audit-api
- description: 'The TCPA Guardian projection of the SingleQuery lead audit: given a LeadiD token minted by the Create campaign script, it returns whether a matching TCPA consent disclosure was present on the original'
  name: InfutorData TCPA Guardian (3rd Party) API
  slug: infutordata-tcpa-guardian-3rd-party-api
- description: Real-time GET query (SinglePreAudit) that lets a publisher or lead seller test a lead against a named advertiser's default audit profile BEFORE selling it, returning the yellow and red flags that adve
  name: InfutorData Pre-Audit API
  slug: infutordata-pre-audit-api
- description: 'The batch counterpart to the real-time LeadiD queries — a versioned REST surface on myJornaya for driving Activate audience instances: list the Activate instances on an account, retrieve a presigned u'
  name: InfutorData Activate API
  slug: infutordata-activate-api
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://infutor.com/feed/
- group: auth
  href: https://artifacts.apis.io/infutor/security/infutor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infutor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infutor.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.infutor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.infutor.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.infutor.com/docs/infutor-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.infutor.com/docs/intelligence-getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.infutor.com/
- group: company
  title: ''
  type: Blog
  url: https://infutor.com/category/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infutor.com/privacy-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infutor.com/terms-and-conditions/
- group: auth
  href: https://artifacts.apis.io/infutor/authentication/infutor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infutor-authentication.yml
- group: design
  href: https://artifacts.apis.io/infutor/conventions/infutor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infutor-conventions.yml
- group: start
  href: https://artifacts.apis.io/infutor/sandbox/infutor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infutor-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/infutor/llms/infutor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infutor-llms.txt
- group: start
  title: ''
  type: Login
  url: https://app.jornaya.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infutor.com
- group: design
  href: https://artifacts.apis.io/infutor/lifecycle/infutor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infutor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infutor/errors/infutor-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/infutor-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/infutor/rate-limits/infutor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infutor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infutor/plans/infutor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infutor-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/infutor/packages/infutor-packages.yml
  title: ''
  type: Packages
  url: packages/infutor-packages.yml
- group: design
  href: https://artifacts.apis.io/infutor/components/infutor-components.yml
  title: ''
  type: Components
  url: components/infutor-components.yml
- group: design
  href: https://artifacts.apis.io/infutor/data-model/infutor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infutor-data-model.yml
- group: design
  href: https://artifacts.apis.io/infutor/conformance/infutor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infutor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infutor/mcp/infutor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infutor-mcp.yml
- group: other
  href: https://artifacts.apis.io/infutor/privacy/infutor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infutor-privacy-policy.yml
created: '2026-07-17'
description: InfutorData (part of ActiveProspect, formerly Infutor / Jornaya / LeadiD) is a consumer identity and data-solutions provider that helps marketers identify, understand, and reach consumers while maintaining privacy and compliance. Its platform delivers identity resolution and completion, identity scoring, consumer data enrichment and attributes, audience activation, and lead-quality and TCPA compliance tooling (TCPA Guardian, LeadiD tokens). Real-time query APIs on api.leadid.com support authentication, lead audit, intelligence, and privacy-guardian lookups, documented in the InfutorData help center. Backed by Norwest Venture Partners.
image: https://infutor.com/wp-content/uploads/2026/04/ID_primary_logo.png
layout: provider
modified: '2026-10-06'
name: Infutor
nav: Providers
network: true
overview: 'Infutor is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity Resolution, Consumer Data, Data Enrichment, and Lead Verification.


  Infutor''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 20 more developer resources.'
plans:
- name: Infutor Plans Pricing
  plan_count: 0
  slug: infutor-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Infutor Rate Limits
  slug: infutor-rate-limits
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 33.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 34.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infutor/infutor-2026-07-25T222430.png
security:
- kind: authentication
  name: Infutor Authentication
  slug: infutor-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Infutor Domain Security
  slug: infutor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infutor
tags:
- Company
- Identity Resolution
- Consumer Data
- Data Enrichment
- Lead Verification
- TCPA Compliance
- Marketing
- Identity
website: https://infutor.com
---
