---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.complete.so/
- group: company
  title: ''
  type: Blog
  url: https://www.complete.so/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.complete.so/integrations
- group: company
  title: ''
  type: About
  url: https://www.complete.so/about
- group: start
  title: ''
  type: SignUp
  url: https://www.complete.so/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.complete.so/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.complete.so/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.complete.so/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.complete.so
- group: auth
  title: ''
  type: Security
  url: https://www.complete.so/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.complete.so/security
- group: auth
  href: https://artifacts.apis.io/complete/security/complete-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/complete-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/complete/security/complete-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/complete-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/complete/security/complete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complete-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/complete/terms/complete-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complete-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complete/privacy/complete-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complete-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complete/compliance/complete-compliance.yml
  title: ''
  type: Attestations
  url: compliance/complete-compliance.yml
- group: other
  href: https://artifacts.apis.io/complete/eligibility/complete-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complete-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/complete/ai-preferences/complete-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/complete-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/complete/data-license/complete-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complete-data-license.yml
created: '2026-07-17'
description: Complete is a compensation management platform that helps companies design, manage, and communicate employee compensation with clarity — from job offers and team leveling through planning, total rewards, and ongoing team monitoring. The product suite includes Interactive Offers (digital offer portals for candidates), Team Leveling (career progression frameworks and salary bands), Planning (spreadsheet-free compensation budgeting), Total Rewards (employee-facing statements of full compensation value), and Compy, a set of AI agents that automate compensation-cycle prep, offer generation, band building, and rewards analysis. Complete connects to compensation data through 100+ HRIS, ATS, and equity integrations (Workday, BambooHR, Gusto, Rippling, Ashby, and others). The company is a portfolio company of Accel and was added to the API Evangelist network as a lead for enrichment. Complete does not currently publish a public developer API, developer portal, or OpenAPI; its integration
  surface is delivered as prebuilt HRIS/ATS/equity connectors rather than a documented public API.
image: https://cdn.prod.website-files.com/62e16ef1d63bf53422b973f4/6303d378ee6bafd8f4a88208_completeog.png
layout: provider
modified: '2026-07-18'
name: Complete
nav: Providers
network: true
overview: 'Complete is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Compensation, Human Resources, and Total Rewards.


  Complete''s developer surface includes engineering blog, signup flow, and 18 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 20.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complete/complete-2026-07-25T210153.png
security:
- kind: domain-security
  name: Complete Domain Security
  slug: complete-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Complete Vulnerability Disclosure
  slug: complete-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Complete Trust Center
  slug: complete-trust-center
  summary_line: SOC 2, ISO 27001
slug: complete
tags:
- Company
- Payments
- Compensation
- Human Resources
- Total Rewards
- Compensation Management
- Software-as-a-Service
website: https://www.complete.so/
---
