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
  url: https://www.build.inc
- group: other
  title: ''
  type: Company
  url: https://www.build.inc/company
- group: company
  title: ''
  type: Blog
  url: https://www.build.inc/blog
- group: start
  title: ''
  type: Login
  url: https://app.build.inc/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.build.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.build.inc/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.build.inc/security
- group: auth
  title: ''
  type: Compliance
  url: https://build.inc/trust
- group: auth
  href: https://artifacts.apis.io/build/security/build-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/build-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/build/security/build-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/build-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/build/security/build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/build-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/build/well-known/build-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/build-security.txt
- group: agent
  href: https://artifacts.apis.io/build/well-known/build-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/build-well-known.yml
- group: agent
  href: https://artifacts.apis.io/build/llms/build-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/build-llms.txt
- group: commercial
  href: https://artifacts.apis.io/build/terms/build-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/build-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/build/privacy/build-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/build-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/build/compliance/build-compliance.yml
  title: ''
  type: Attestations
  url: compliance/build-compliance.yml
- group: other
  href: https://artifacts.apis.io/build/eligibility/build-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/build-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/build/ai-preferences/build-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/build-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/build/data-license/build-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/build-data-license.yml
created: '2026-07-17'
description: Build is an AI-native operating partner for the built world, pairing autonomous AI agents (its "Dougie" platform) with deep domain expertise to accelerate commercial real estate and infrastructure development. The platform automates mission-critical development workflows including site selection, due diligence, underwriting, investment-committee memos, test-fit analysis, market and zoning research, environmental diligence, and ESG reporting. Build serves institutional clients across data centers, industrials, energy, power, office, telecommunications, mixed-use, hotels, and multifamily. Backed by Index Ventures; profiled in the API Evangelist network. Build is a services company and does not currently publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/build.png
layout: provider
modified: '2026-07-18'
name: Build
nav: Providers
network: true
overview: 'Build is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Artificial Intelligence, AI Agents, and Real Estate.


  Build''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 19.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 14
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
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/build/build-2026-07-25T204043.png
security:
- kind: domain-security
  name: Build Domain Security
  slug: build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Build Vulnerability Disclosure
  slug: build-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Build Trust Center
  slug: build-trust-center
  summary_line: SOC 2
slug: build
tags:
- Company
- Business Applications
- Artificial Intelligence
- AI Agents
- Real Estate
- Commercial Real Estate
- Infrastructure
- Construction
- ESG
- Due Diligence
website: https://www.build.inc
---
