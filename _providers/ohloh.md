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
  band: human-only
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
    error_semantics: false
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The REST API for Black Duck Open Hub (formerly Ohloh). Returns XML wrapped in a <response> root element that always carries a <status> (success/failed) and an <error> on failure. Requests append .xml '
  name: Open Hub API (Ohloh)
  slug: open-hub-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ohloh/security/ohloh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohloh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openhub.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/blackducksoftware/ohloh_api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/blackducksoftware/ohloh_api
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/blackducksoftware/ohloh_api/tree/master/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/blackducksoftware/ohloh_api/blob/master/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blackducksoftware
- group: start
  title: ''
  type: SignUp
  url: https://www.openhub.net/accounts/me/api_keys/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.blackduck.com/s/article/Black-Duck-Open-Hub-API-Use-Agreement
- group: auth
  href: https://artifacts.apis.io/ohloh/authentication/ohloh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohloh-authentication.yml
- group: design
  href: https://artifacts.apis.io/ohloh/conventions/ohloh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ohloh-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ohloh/rate-limits/ohloh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ohloh-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ohloh/conformance/ohloh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ohloh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ohloh/mcp/ohloh-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ohloh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ohloh/well-known/ohloh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ohloh-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ohloh/llms/ohloh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohloh-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ohloh/terms/ohloh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ohloh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ohloh/eligibility/ohloh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ohloh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ohloh/ai-preferences/ohloh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ohloh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ohloh/data-license/ohloh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ohloh-data-license.yml
created: '2026-07-17'
description: Ohloh is the open source directory and analytics service that was rebranded as Black Duck Open Hub (openhub.net) after Black Duck Software acquired it. It tracks hundreds of thousands of open source projects, their code, contributors, languages, licenses and activity, and exposes this data through a public REST API. The Open Hub / Ohloh API returns XML, authenticates with an api_key HTTP parameter (plus OAuth 2.0 for write access and private account data), is rate limited to 1,000 requests per key per day, and covers resources such as projects, accounts, organizations, analyses, languages, stacks, factoids and contributor facts. This profile was added to the API Evangelist network as a stub and enriched from the provider's public documentation.
image: https://avatars.githubusercontent.com/blackducksoftware
layout: provider
modified: '2026-07-20'
name: Ohloh
nav: Providers
network: true
overview: 'Ohloh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Open Source Directory, Code Analytics, and Software Composition.


  Ohloh''s developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, and 15 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 1
  name: Ohloh Rate Limits
  slug: ohloh-rate-limits
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 25.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ohloh/ohloh-2026-08-07T190035.png
security:
- kind: authentication
  name: Ohloh Authentication
  slug: ohloh-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ohloh Domain Security
  slug: ohloh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ohloh
tags:
- Company
- Open Source
- Open Source Directory
- Code Analytics
- Software Composition
- DEVELOPER DATA
- Project
- Contributors
- Black Duck
website: https://www.openhub.net
---
