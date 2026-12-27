---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Microsoft publishes no public REST API for Microsoft Forms (the former Microsoft Graph forms-overview page now returns 404). The only documented programmatic surface is the Microsoft-published Microso
  name: Microsoft Forms Connector
  slug: graph-forms-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-forms/llms/microsoft-forms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-forms-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-forms/well-known/microsoft-forms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-forms-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-forms/well-known/microsoft-forms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-forms-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-forms/hosts/microsoft-forms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-forms-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-forms/vendors/microsoft-forms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-forms-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azurenetworkingblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-forms/security/microsoft-forms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-forms-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-forms/rate-limits/microsoft-forms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-forms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-forms/finops/microsoft-forms-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-forms-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-forms/security/microsoft-forms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-forms-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MicrosoftDocs
- group: start
  title: ''
  type: Portal
  url: https://forms.office.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-365/online-surveys-polls-quizzes
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-forms/terms/microsoft-forms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-forms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-forms/eligibility/microsoft-forms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-forms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-forms/ai-preferences/microsoft-forms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-forms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-forms/data-license/microsoft-forms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-forms-data-license.yml
coverage:
  checked: '2026-11-12'
  detail: Microsoft Graph's Forms reference page now 404s and Forms data is reachable only through the Microsoft Forms Power Platform connector (two actions, one trigger), with no public REST host or OpenAPI.
  evidence:
  - status: 404
    url: https://learn.microsoft.com/en-us/graph/api/resources/forms-overview
  - status: 200
    url: https://learn.microsoft.com/en-us/connectors/microsoftforms/
  reason: marketplace-only
  state: gated
created: '2024-01-01'
description: Microsoft Forms is a web-based application for creating surveys, quizzes, and polls. It provides API access through Microsoft Graph for managing forms, retrieving responses, and integrating form functionality into custom applications.
finops:
- has_sources: false
  method: generated
  name: Microsoft Forms Finops
  primary_unit: request
  service_category: API
  slug: microsoft-forms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-forms.png
layout: provider
modified: '2026-04-28'
name: Microsoft Forms
nav: Providers
network: true
overview: 'Microsoft Forms is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Forms, Microsoft, Microsoft 365, Quizzes, and Surveys.


  Microsoft Forms'' developer surface includes changelog, engineering blog, getting-started guide, documentation, developer portal, authentication, support, and 21 more developer resources.'
plans:
- name: Microsoft Forms Plans Pricing
  plan_count: 0
  slug: microsoft-forms-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Microsoft Forms Rate Limits
  slug: microsoft-forms-rate-limits
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 30.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 47.6
  previous_composite: 32.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microsoft-forms/microsoft-forms-2026-06-20T185503.png
security:
- kind: domain-security
  name: Microsoft Forms Domain Security
  slug: microsoft-forms-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Forms Vulnerability Disclosure
  slug: microsoft-forms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: microsoft-forms
tags:
- Forms
- Microsoft
- Microsoft 365
- Quizzes
- Surveys
website: https://www.microsoft.com/en-us/microsoft-365/online-surveys-polls-quizzes
---
