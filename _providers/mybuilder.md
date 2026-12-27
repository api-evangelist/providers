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
- group: company
  title: ''
  type: Blog
  url: https://www.mybuilder.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.mybuilder.com
- group: operate
  title: ''
  type: Support
  url: https://support.mybuilder.com/s/contactsupport
- group: commercial
  title: ''
  type: Pricing
  url: https://support.mybuilder.com/s/article/What-are-the-fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mybuilder.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mybuilder.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mybuilder
- group: agent
  href: https://artifacts.apis.io/mybuilder/well-known/mybuilder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mybuilder-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mybuilder/well-known/mybuilder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mybuilder-security.txt
- group: auth
  href: https://artifacts.apis.io/mybuilder/security/mybuilder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybuilder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mybuilder/security/mybuilder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mybuilder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mybuilder/security/mybuilder-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mybuilder-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/mybuilder/terms/mybuilder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mybuilder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mybuilder/privacy/mybuilder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mybuilder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mybuilder/eligibility/mybuilder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mybuilder-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mybuilder/ai-preferences/mybuilder-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mybuilder-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mybuilder/data-license/mybuilder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mybuilder-data-license.yml
created: '2026-07-17'
description: MyBuilder is a UK online marketplace that connects homeowners with local, reviewed tradespeople for home improvement, repair and maintenance work. Founded in 2004 by stonemason Ryan Notz and headquartered in London, the platform lets homeowners post a job for free, review interested tradespeople by their profiles, work history and customer feedback, and shortlist the ones they want to hire. Tradespeople browse leads for free and pay a fee only when a customer shortlists them. MyBuilder was acquired by IAC's HomeAdvisor in 2017 and now operates as part of the Instapro Group of European home-services marketplaces. MyBuilder is a consumer-facing web platform and does not publish a public developer API; this profile captures its public identity, security and domain posture.
image: https://www.mybuilder.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: MyBuilder
nav: Providers
network: true
overview: 'MyBuilder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, Tradespeople, and Home Improvement.


  MyBuilder''s developer surface includes engineering blog, support, pricing, and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mybuilder/mybuilder-2026-08-07T184510.png
security:
- kind: domain-security
  name: MyBuilder Domain Security
  slug: mybuilder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyBuilder Vulnerability Disclosure
  slug: mybuilder-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mybuilder
tags:
- Company
- Home Services
- Marketplace
- Tradespeople
- Home Improvement
- Local Services
- United Kingdom
- Consumer
website: https://www.mybuilder.com
---
