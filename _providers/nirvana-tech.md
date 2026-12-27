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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/nirvana-tech/security/nirvana-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nirvana-tech-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.nirvanatech.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/nirvana-tech/security/nirvana-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nirvana-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nirvanatech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nirvanatech.com/blog
- group: start
  title: ''
  type: Login
  url: https://agents.nirvanatech.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nirvanatech.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nirvanatech.com/privacy
- group: commercial
  href: https://artifacts.apis.io/nirvana-tech/terms/nirvana-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nirvana-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nirvana-tech/privacy/nirvana-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nirvana-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nirvana-tech/eligibility/nirvana-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nirvana-tech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nirvana-tech/ai-preferences/nirvana-tech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nirvana-tech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nirvana-tech/data-license/nirvana-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nirvana-tech-data-license.yml
created: '2026-07-17'
description: Nirvana Insurance (Nirvana Tech, Inc.) is a technology-driven commercial trucking insurance provider that pairs A-rated fleet insurance coverage with an AI-powered active safety platform. Nirvana ingests telematics and connected-vehicle data from motor carriers to price risk more accurately, help fleets save up to 20% on premiums, and reduce accidents through real-time safety alerts, driver coaching, and predictive risk scoring. The company serves fleets and independent insurance agents through a digital quoting and policy-management agent portal, and is backed by General Catalyst. Nirvana raised a Series D round to expand its data-driven insurance and safety products across the trucking industry. As of this profile Nirvana operates a marketing site plus an agent sign-in portal and does not publish a public developer API, SDKs, or API documentation.
image: https://cdn.prod.website-files.com/66b7f3068b19345bbd14c747/69c65dec9be8bcd4289f62e9_OG-Nirvana-Insurance-homepage.webp
layout: provider
modified: '2026-07-20'
name: Nirvana Tech
nav: Providers
network: true
overview: 'Nirvana Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Commercial Trucking, and Fleet Safety.


  Nirvana Tech''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 16.6
      score: 18.4
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nirvana-tech/nirvana-tech-2026-08-07T185338.png
security:
- kind: domain-security
  name: Nirvana Tech Domain Security
  slug: nirvana-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nirvana Tech Vulnerability Disclosure
  slug: nirvana-tech-vulnerability-disclosure
  summary_line: no policy recorded
slug: nirvana-tech
tags:
- Company
- Insurance
- Insurtech
- Commercial Trucking
- Fleet Safety
- Telematics
- Artificial Intelligence
- Risk Management
- Connected Vehicles
website: https://www.nirvanatech.com/
---
