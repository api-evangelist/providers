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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.pave.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pave.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.pave.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.pave.com/insights
- group: build
  title: ''
  type: Integrations
  url: https://www.pave.com/products/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pave.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pave.com/company/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.pave.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.pave.com/company/security-and-privacy
- group: auth
  href: https://artifacts.apis.io/pave/security/pave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pave/security/pave-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/pave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pave/security/pave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pave-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pave.com/company/security-and-privacy
- group: commercial
  href: https://artifacts.apis.io/pave/terms/pave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pave/privacy/pave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pave/compliance/pave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pave-compliance.yml
- group: other
  href: https://artifacts.apis.io/pave/eligibility/pave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pave/ai-preferences/pave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pave/data-license/pave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pave-data-license.yml
created: '2026-07-17'
description: Pave is an AI-native compensation management platform that helps organizations make data-driven pay decisions. It combines real-time market benchmarking (compensation data sourced from 9,000+ companies), automated market pricing and salary-range building, merit-cycle and compensation-planning workflows, an employee-facing total rewards portal, and visual offer letters into one system. Pave connects to HRIS, ATS, equity-management, and performance-management systems to create a single source of truth for an organization's compensation ecosystem. Pave does not currently publish a public developer API or developer portal; its integration surface is inbound connectors to systems of record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pave.png
layout: provider
modified: '2026-07-20'
name: Pave
nav: Providers
network: true
overview: 'Pave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compensation, Human Resources, Compensation Benchmarking, and Market Data.


  Pave''s developer surface includes pricing, support, engineering blog, and 16 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 20.6
      score: 29.3
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.96
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pave/pave-2026-08-07T191625.png
security:
- kind: domain-security
  name: Pave Domain Security
  slug: pave-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pave Vulnerability Disclosure
  slug: pave-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Pave Trust Center
  slug: pave-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: pave
tags:
- Company
- Compensation
- Human Resources
- Compensation Benchmarking
- Market Data
- People Analytics
- Total Rewards
website: https://www.pave.com/
---
