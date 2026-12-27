---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SOCi's customer-facing REST API, reachable at https://app.meetsoci.com/api. Authentication uses a per-user SOCi API key issued from User Settings inside the platform, together with the customer's orga
  name: SOCi Platform API
  slug: soci-platform-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/soci/security/soci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soci.ai/
- group: other
  title: ''
  type: Platform
  url: https://www.soci.ai/platform/
- group: company
  title: ''
  type: About
  url: https://www.soci.ai/about/
- group: company
  title: ''
  type: Blog
  url: https://www.soci.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.soci.ai/release-notes/
- group: operate
  href: https://artifacts.apis.io/soci/changelog/soci-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soci-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://app.meetsoci.com/admin/login
- group: operate
  title: ''
  type: Support
  url: https://support.meetsoci.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meetsoci
- group: build
  title: ''
  type: Integrations
  url: https://www.soci.ai/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soci.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soci.ai/privacy-notice/
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.soci.ai/dpa/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.soci.ai/subprocessors/
- group: operate
  title: ''
  type: SLA
  url: https://www.soci.ai/sla/
- group: auth
  title: ''
  type: Security
  url: https://www.soci.ai/information-security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.soci.ai/information-security/
- group: auth
  href: https://artifacts.apis.io/soci/security/soci-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soci-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/soci/llms/soci-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soci-llms.txt
- group: design
  href: https://artifacts.apis.io/soci/lifecycle/soci-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soci-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soci/conformance/soci-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soci-conformance.yml
- group: auth
  href: https://artifacts.apis.io/soci/security/soci-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soci-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Trust
  url: https://trust.meetsoci.com/
- group: commercial
  href: https://artifacts.apis.io/soci/terms/soci-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soci-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soci/privacy/soci-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soci-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soci/compliance/soci-compliance.yml
  title: ''
  type: Attestations
  url: compliance/soci-compliance.yml
- group: other
  href: https://artifacts.apis.io/soci/eligibility/soci-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soci-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/soci/ai-preferences/soci-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/soci-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/soci/data-license/soci-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soci-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: SOCi's endpoint reference at uni-select.meetsoci.com/docs/index.html returns the SOCi application sign-in page to anonymous visitors, and developers.meetsoci.com 302s to app.meetsoci.com/admin/login, so the live API at app.meetsoci.com/api is reachable but its operation contract is published only to signed-in customers.
  evidence:
  - status: 200
    url: https://uni-select.meetsoci.com/docs/index.html
  - status: 302
    url: https://developers.meetsoci.com/
  - status: 200
    url: https://app.meetsoci.com/api/reviews
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: SOCi, Inc. is a San Diego-based marketing platform for multi-location brands, franchises and enterprises, marketed as an "agentic workforce" for localized marketing. The SOCi Genius platform centralizes local search and listings management, reputation and review management, social publishing and engagement, local advertising, surveys and reporting across 140+ connected platforms including Google Business Profile, Facebook, Instagram, Yelp, Apple Business Connect and TikTok. SOCi exposes a REST API at app.meetsoci.com/api authenticated with a per-user API key issued from the platform's User Settings screen, but the developer reference is served only to signed-in customers; there is no public developer portal, published OpenAPI, or self-serve sign-up.
image: https://sociai-www.nyc3.digitaloceanspaces.com/wp-content/uploads/2024/07/27120043/black-text-logo-scoi.svg
layout: provider
modified: '2026-08-05'
name: SOCi
nav: Providers
network: true
overview: 'SOCi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Local Marketing, Multi-Location, and Reputation Management.


  SOCi''s developer surface includes engineering blog, changelog, support, and 27 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 15.1
      score: 41.5
      weight: 0.15
    base: 28.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soci/soci-2026-09-02T160039.png
security:
- kind: authentication
  name: SOCi Authentication
  slug: soci-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SOCi Domain Security
  slug: soci-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SOCi Vulnerability Disclosure
  slug: soci-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: SOCi Trust Center
  slug: soci-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 42001:2023
slug: soci
tags:
- Company
- Marketing
- Local Marketing
- Multi-Location
- Reputation Management
- Listings Management
- Social Media Management
- Reviews
- Franchise
- Local SEO
website: https://www.soci.ai/
---
