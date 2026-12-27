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
api_count: 1
apis:
- description: Read-oriented JSON REST API exposing a Getro network's companies, jobs and contacts, plus shared reference collections (job functions, industry tags, locations). Bearer API-key auth, URI-path versioni
  name: Getro Network API v2
  slug: getro-network-api-v2
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://getro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getro.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getro.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getro.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getro.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.getro.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getro.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getro
- group: auth
  href: https://artifacts.apis.io/getro/authentication/getro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getro-authentication.yml
- group: operate
  href: https://artifacts.apis.io/getro/rate-limits/getro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/getro/conventions/getro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getro-conventions.yml
- group: design
  href: https://artifacts.apis.io/getro/errors/getro-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/getro-error-codes.yml
- group: design
  href: https://artifacts.apis.io/getro/lifecycle/getro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getro/data-model/getro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getro-data-model.yml
- group: agent
  href: https://artifacts.apis.io/getro/mcp/getro-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/getro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getro/llms/getro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getro-llms.txt
- group: auth
  href: https://artifacts.apis.io/getro/security/getro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/getro/terms/getro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getro/eligibility/getro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getro/ai-preferences/getro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getro/data-license/getro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getro-data-license.yml
created: '2026-07-17'
description: Getro provides talent and hiring software for venture-capital firms and professional communities. Its flagship product GetroJobs aggregates every open role across a network's companies into a single automatically-updated job board, while GetroConnect adds a relationship layer for warm introductions at scale — People Finder, Company Research, contact outreach and lightweight CRM. Getro exposes a Network API (v2), a read-oriented JSON REST API that lets a network programmatically page through its companies, jobs and contacts. The API is authenticated with a bearer API key, versioned in the URI path, rate limited to 30 requests per minute, and documented on the Getro developer portal. Getro was founded out of the Techstars community and is now part of Findem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getro.png
layout: provider
modified: '2026-07-19'
name: Getro
nav: Providers
network: true
overview: 'Getro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Talent, Hiring, and Recruiting.


  Getro''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 17 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 1
  name: Getro Rate Limits
  slug: getro-rate-limits
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 28.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getro/getro-2026-07-25T215739.png
security:
- kind: authentication
  name: Getro Authentication
  slug: getro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Getro Domain Security
  slug: getro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getro
tags:
- Company
- Job
- Talent
- Hiring
- Recruiting
- Job Board
- Venture Capital
- Networks
- CRM
website: https://getro.com/
---
