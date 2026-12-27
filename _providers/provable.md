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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Aurora Connect (Buf) API for the SEC-registered securities-finance ATS — authentication, company/instrument reference, order management (OMS), venue order book, contract requests, contract lifecyc
  name: Aurora API
  slug: aurora-api
artifact_total: 6
asyncapis:
- description: ''
  name: Provable Events Webhooks
  slug: provable-events-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.provablemarkets.com/
- group: auth
  href: https://artifacts.apis.io/provable/security/provable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provable-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.provablemarkets.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.provablemarkets.com/workflows
- group: docs
  title: ''
  type: APIReference
  url: https://developer.provablemarkets.com/api/connectapi
- group: operate
  title: ''
  type: Support
  url: https://provablemarkets.com/contact
- group: company
  title: ''
  type: Blog
  url: https://provablemarkets.com/news-insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://provablemarkets.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://provablemarkets.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://provablemarkets.com/
- group: agent
  href: https://artifacts.apis.io/provable/llms/provable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/provable-llms.txt
- group: agent
  href: https://artifacts.apis.io/provable/well-known/provable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/provable-well-known.yml
- group: auth
  href: https://artifacts.apis.io/provable/authentication/provable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/provable-authentication.yml
- group: design
  href: https://artifacts.apis.io/provable/conventions/provable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/provable-conventions.yml
- group: design
  href: https://artifacts.apis.io/provable/asyncapi/provable-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/provable-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/provable/mcp/provable-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/provable-mcp.yml
- group: design
  href: https://artifacts.apis.io/provable/conformance/provable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/provable-conformance.yml
- group: design
  href: https://artifacts.apis.io/provable/lifecycle/provable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/provable-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/provable/changelog/provable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/provable-changelog.yml
- group: design
  href: https://artifacts.apis.io/provable/data-model/provable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/provable-data-model.yml
- group: agent
  href: https://artifacts.apis.io/provable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/provable/terms/provable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/provable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/provable/privacy/provable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/provable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/provable/compliance/provable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/provable-compliance.yml
- group: other
  href: https://artifacts.apis.io/provable/eligibility/provable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/provable-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/provable/data-license/provable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/provable-data-license.yml
created: '2026-07-17'
description: 'Provable Markets is a New York and Amsterdam based financial technology firm operating Aurora, the first new SEC-registered Alternative Trading System (ATS) for securities finance in over a decade. Through Aurora Marketplace and Aurora Trade Manager, Provable delivers front-, middle-, and back-office technology for the securities lending market: automated trade matching, contract lifecycle management (returns, recalls, marks, rate changes), and CCP connectivity via NSCC. Its cloud-native platform exposes open APIs — a Connect/gRPC Aurora API, FIX specifications, and WebSocket/webhook event streams — and it is a FINRA member registered as an SEC ATS with SOC 2 and ISO 27001 certifications.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/provable.png
layout: provider
modified: '2026-07-20'
name: Provable
nav: Providers
network: true
overview: 'Provable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Securities Lending, Capital Markets, Fintech, and Trading.


  The Provable catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Provable''s developer surface includes documentation, API reference, support, engineering blog, authentication, changelog, and 20 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 20.6
      score: 38.6
      weight: 0.15
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 37.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/provable/provable-2026-08-17T081404.png
security:
- kind: authentication
  name: Provable Authentication
  slug: provable-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Provable Domain Security
  slug: provable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Manage an Aurora securities-lending contract lifecycle
  slug: provable-contract-lifecycle
  url: https://artifacts.apis.io/provable/skills/provable-contract-lifecycle.md
- name: Place and manage a securities-lending order on Aurora
  slug: provable-place-and-manage-order
  url: https://artifacts.apis.io/provable/skills/provable-place-and-manage-order.md
slug: provable
tags:
- Company
- Securities Lending
- Capital Markets
- Fintech
- Trading
- Alternative Trading System
- Post-Trade
- gRPC
- FIX
website: https://www.provablemarkets.com/
---
