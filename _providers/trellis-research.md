---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST Data API (V2, May 2024) for programmatic access to U.S. state and federal trial court data — Search (Boolean/query over Cases, Documents, Rulings with filtering and sorting), Rulings, Judges, Usa
  name: Trellis Trial Court Data API
  slug: trellis-trial-court-data-api
artifact_total: 8
asyncapis:
- description: ''
  name: Trellis Research Webhooks
  slug: trellis-research-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/trellis-research/plans/trellis-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trellis-research-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.trellis.law/feed/
- group: company
  title: ''
  type: Website
  url: https://trellis.law/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.trellis.law/trellis-api
- group: docs
  title: ''
  type: Documentation
  url: https://support.trellis.law/
- group: docs
  title: ''
  type: APIReference
  url: https://support.trellis.law/trellis-api
- group: company
  title: ''
  type: Blog
  url: https://blog.trellis.law/
- group: operate
  title: ''
  type: Support
  url: https://support.trellis.law/
- group: start
  title: ''
  type: SignUp
  url: https://trellis.law/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trellis.law/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trellis.law/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trellis.law/
- group: agent
  href: https://artifacts.apis.io/trellis-research/mcp/trellis-research-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trellis-research-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trellis-research/authentication/trellis-research-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trellis-research-authentication.yml
- group: design
  href: https://artifacts.apis.io/trellis-research/asyncapi/trellis-research-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trellis-research-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trellis-research/conventions/trellis-research-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trellis-research-conventions.yml
- group: design
  href: https://artifacts.apis.io/trellis-research/lifecycle/trellis-research-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trellis-research-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/trellis-research/changelog/trellis-research-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trellis-research-changelog.yml
- group: design
  href: https://artifacts.apis.io/trellis-research/conformance/trellis-research-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trellis-research-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trellis-research/well-known/trellis-research-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trellis-research-well-known.yml
- group: agent
  href: https://artifacts.apis.io/trellis-research/llms/trellis-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trellis-research-llms.txt
- group: auth
  href: https://artifacts.apis.io/trellis-research/security/trellis-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellis-research-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trellis-research/terms/trellis-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trellis-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trellis-research/privacy/trellis-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trellis-research-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trellis-research/eligibility/trellis-research-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trellis-research-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trellis-research/ai-preferences/trellis-research-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trellis-research-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trellis-research/data-license/trellis-research-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trellis-research-data-license.yml
created: '2026-07-17'
description: Trellis (trellis.law) is an AI-powered state and federal court research and litigation analytics platform built by litigators for legal teams. It aggregates the most extensive U.S. trial court data available — State Trial, Federal, District, Appellate, Supreme Court, and Bankruptcy cases across all 50 states plus DC — and exposes it through Smart Search, a REST Data API (V2, with federal and PACER integration), and a remote OAuth-secured MCP server. Capabilities include case/docket search, document retrieval, tentative rulings, verdict records, judge and firm analytics, party and expert search, case/topic alerts, and webhook notifications for docket refreshes.
finops:
- has_sources: true
  method: derived
  name: Trellis Research Finops
  primary_unit: account
  service_category: ''
  slug: trellis-research-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trellis-research.png
layout: provider
mcp_servers:
- description: Official remote MCP server from Trellis (trellis.law) exposing litigation research tools over U.S. state, federal, appellate, supreme, and bankruptcy court data — case search, document retrieval, tent
  name: Trellis Law MCP
  slug: trellis-law-mcp
modified: '2026-10-06'
name: Trellis Research
nav: Providers
network: true
overview: 'Trellis Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Research, Court Records, and Litigation Analytics.


  The Trellis Research catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Trellis Research''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, changelog, and 20 more developer resources.'
plans:
- name: Trellis Research Plans Pricing
  plan_count: 3
  slug: trellis-research-plans-pricing
- name: Trellis Research Price Estimates
  plan_count: 0
  slug: trellis-research-price-estimates
random_paper: 17
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 47.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.21
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 48.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trellis-research/trellis-research-2026-08-17T082432.png
security:
- kind: authentication
  name: Trellis Research Authentication
  slug: trellis-research-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Trellis Research Domain Security
  slug: trellis-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trellis-research
tags:
- Company
- Legal
- Legal Research
- Court Records
- Litigation Analytics
- Judicial Analytics
- Legal Data
- MCP
website: https://trellis.law/
---
