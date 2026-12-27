---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
- description: RESTful JSON API to build and manage backstitch topics — content feeds assembled from social, RSS, video, deals, subreddit, and custom sources with include/exclude/NSFW filters — and to retrieve norma
  name: backstitch Content Curation API
  slug: backstitch-content-curation-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/backstitch/plans/backstitch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backstitch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/backstitch/rate-limits/backstitch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backstitch-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/backstitch/security/backstitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backstitch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.backstitch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.backstit.ch/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.backstit.ch/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/backstitch
- group: operate
  title: ''
  type: Support
  url: https://www.backstitch.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.backstitch.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backstitch.io/website-privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.backstitch.io/
- group: auth
  href: https://artifacts.apis.io/backstitch/authentication/backstitch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backstitch-authentication.yml
- group: design
  href: https://artifacts.apis.io/backstitch/errors/backstitch-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/backstitch-error-codes.yml
- group: design
  href: https://artifacts.apis.io/backstitch/lifecycle/backstitch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/backstitch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/backstitch/conventions/backstitch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/backstitch-conventions.yml
- group: design
  href: https://artifacts.apis.io/backstitch/data-model/backstitch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/backstitch-data-model.yml
- group: design
  href: https://artifacts.apis.io/backstitch/components/backstitch-components.yml
  title: ''
  type: Components
  url: components/backstitch-components.yml
- group: agent
  href: https://artifacts.apis.io/backstitch/mcp/backstitch-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/backstitch-mcp.yml
- group: agent
  href: https://artifacts.apis.io/backstitch/llms/backstitch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backstitch-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.backstit.ch/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.backstitch.com/support-topic/getting-started/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.backstitch.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backstitch.io/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://studio.backstit.ch/
- group: design
  href: https://artifacts.apis.io/backstitch/conformance/backstitch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backstitch-conformance.yml
- group: auth
  href: https://artifacts.apis.io/backstitch/security/backstitch-trust-center.yml
  title: ''
  type: Compliance
  url: security/backstitch-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/backstitch/terms/backstitch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backstitch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backstitch/privacy/backstitch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backstitch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backstitch/compliance/backstitch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/backstitch-compliance.yml
- group: other
  href: https://artifacts.apis.io/backstitch/eligibility/backstitch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backstitch-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/backstitch/data-license/backstitch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backstitch-data-license.yml
created: '2026-07-17'
description: backstitch is a Techstars-backed Kansas City company that operates an employee and total-rewards communications platform (drag-and-drop newsletters, a branded mobile employee app, and personalized total-compensation statements) alongside a developer-facing content-curation API. The backstitch API lets applications build and manage "topics" that aggregate and filter content from social, RSS, video, deals, and custom sources, then retrieve normalized result objects (articles, statuses, photos, videos, products, services, hotels) or embed them with a drop-in JavaScript widget. The API is offered in a legacy v1 and a recommended v2 over REST/JSON, authenticated with an Organization Key plus per-topic tokens.
image: https://www.backstitch.io/hs-fs/hubfs/backstitch_logo_purple_2020.png?width=170&height=36&name=backstitch_logo_purple_2020.png
layout: provider
modified: '2026-08-13'
name: backstitch
nav: Providers
network: true
overview: 'backstitch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Curation, Employee Communications, Internal Communications, and Total Rewards.


  backstitch''s developer surface includes documentation, API reference, support, engineering blog, authentication, getting-started guide, and 25 more developer resources.'
plans:
- name: backstitch Plans Pricing
  plan_count: 0
  slug: backstitch-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: backstitch Rate Limits
  slug: backstitch-rate-limits
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 32.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 34.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backstitch/backstitch-2026-07-25T202231.png
security:
- kind: authentication
  name: backstitch Authentication
  slug: backstitch-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: backstitch Domain Security
  slug: backstitch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: backstitch Vulnerability Disclosure
  slug: backstitch-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: backstitch Trust Center
  slug: backstitch-trust-center
  summary_line: SOC for Service Organizations (AICPA)
slug: backstitch
tags:
- Company
- Content Curation
- Employee Communications
- Internal Communications
- Total Rewards
- Content Aggregation
- Newsletters
- Widgets
- REST
website: https://www.backstitch.io/
---
