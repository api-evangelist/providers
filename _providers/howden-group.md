---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.howdengroup.com/uk-en
- group: company
  title: ''
  type: About
  url: https://www.howdengroup.com/uk-en/about-us
- group: start
  title: ''
  type: Portal
  url: https://parentportal.howdengroup.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/howden-broking-insurance
- group: company
  title: ''
  type: Blog
  url: https://www.howdengroup.com/uk-en/news-insights
- group: operate
  title: ''
  type: Support
  url: https://www.howdengroup.com/uk-en/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.howdengroup.com/howden-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.howdengroup.com/howden-privacy-data-protection-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.howdengroup.com/cookie-policy
- group: other
  title: ''
  type: Complaints
  url: https://www.howdengroup.com/complaints-procedure
- group: company
  title: ''
  type: Careers
  url: https://www.howdengroup.com/uk-en/careers
- group: auth
  title: ''
  type: Security
  url: https://www.howdengroup.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/howden-group/well-known/howden-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/howden-group-security.txt
- group: agent
  href: https://artifacts.apis.io/howden-group/well-known/howden-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/howden-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/howden-group/well-known/howden-group-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/howden-group-robots.txt
- group: agent
  href: https://artifacts.apis.io/howden-group/llms/howden-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/howden-group-llms.txt
- group: design
  href: https://artifacts.apis.io/howden-group/conformance/howden-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/howden-group-conformance.yml
- group: auth
  href: https://artifacts.apis.io/howden-group/security/howden-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/howden-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/howden-group/security/howden-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howden-group-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/howden-group/terms/howden-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/howden-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/howden-group/eligibility/howden-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/howden-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/howden-group/data-license/howden-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/howden-group-data-license.yml
created: '2026-07-25'
description: 'Howden Group Holdings is a London-headquartered, employee-owned international insurance intermediary founded in 1994, operating across retail insurance broking (Howden), specialty and reinsurance broking (Howden Re / Howden Specialty), and managing general agency underwriting (DUAL). Its home market is the United Kingdom and the Lloyd''s of London subscription market, with lines of business spanning property and casualty, specialty, credit and political risk, marine, cyber, employee benefits, and reinsurance. Howden''s API posture is partner-gated and honestly recorded as such: no developer subdomain resolves (developer/developers/docs/api.howdengroup.com all fail DNS) and no /developers, /api or /partners path exists on howdengroup.com. What Howden does operate is real but private broker-to-carrier integration — HowdenCAP''s Tepfin X structured credit placement application holds direct bilateral APIs with insurers (Allianz Trade, AXA XL, Mosaic), and in July 2025 Howden went
  live with ACORD GRLC digital accounting and invoicing standards over ACORD Solutions Group''s ADEPT gateway with retail insurer partner Hiscox. None of that surface is self-serve, documented publicly, or accompanied by a downloadable OpenAPI definition. The only public web surfaces are marketing pages and login walls. Howden does publish two real machine-readable web artifacts — an RFC 9116 security.txt at www.howdengroup.com naming security@howdengrp.com, and an llms.txt overview blurb mirrored across the Howden Re and DUAL brands — plus a robots.txt Content-Signal directive permitting AI training, search and AI input use of its public content.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Howden Group
nav: Providers
network: true
overview: 'Howden Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Brokerage, Insurance Broking, and Reinsurance.


  Howden Group''s developer surface includes developer portal, engineering blog, support, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/howden-group/howden-group-2026-07-25T221536.png
security:
- kind: domain-security
  name: Howden Group Domain Security
  slug: howden-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Howden Group Vulnerability Disclosure
  slug: howden-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: howden-group
tags:
- Insurance
- United Kingdom
- Brokerage
- Insurance Broking
- Reinsurance
- Specialty Insurance
- Managing General Agent
- Employee Benefits
- Credit Insurance
- London Market
- ACORD
website: https://www.howdengroup.com/uk-en
---
