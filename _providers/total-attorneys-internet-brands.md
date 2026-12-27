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
  href: https://artifacts.apis.io/total-attorneys-internet-brands/security/total-attorneys-internet-brands-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/total-attorneys-internet-brands-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/total-attorneys-internet-brands/security/total-attorneys-internet-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/total-attorneys-internet-brands-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.totalattorneys.com/
- group: agent
  href: https://artifacts.apis.io/total-attorneys-internet-brands/well-known/total-attorneys-internet-brands-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/total-attorneys-internet-brands-well-known.yml
- group: auth
  href: https://artifacts.apis.io/total-attorneys-internet-brands/well-known/total-attorneys-internet-brands-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/total-attorneys-internet-brands-security.txt
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/internetbrands-public
- group: agent
  href: https://artifacts.apis.io/total-attorneys-internet-brands/llms/total-attorneys-internet-brands-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/total-attorneys-internet-brands-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.internetbrands.com/ibterms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.internetbrands.com/privacy/privacy-main
- group: commercial
  href: https://artifacts.apis.io/total-attorneys-internet-brands/terms/total-attorneys-internet-brands-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/total-attorneys-internet-brands-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/total-attorneys-internet-brands/privacy/total-attorneys-internet-brands-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/total-attorneys-internet-brands-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/total-attorneys-internet-brands/eligibility/total-attorneys-internet-brands-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/total-attorneys-internet-brands-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/total-attorneys-internet-brands/ai-preferences/total-attorneys-internet-brands-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/total-attorneys-internet-brands-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/total-attorneys-internet-brands/data-license/total-attorneys-internet-brands-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/total-attorneys-internet-brands-data-license.yml
created: '2026-07-17'
description: Total Attorneys is a legal marketing and lead-generation brand owned by Internet Brands. Originally a legal practice-management and client-intake SaaS backed by Bain Capital Ventures, the service was folded into the Martindale-Avvo network, and as of April 1, 2019 its attorney lead-generation offering transitioned to the Martindale-Nolo Pay Per Lead program. The totalattorneys.com site today markets pay-per-lead attorney marketing across practice areas such as bankruptcy, criminal defense, DUI/DWI, divorce, and personal injury. No public developer program or API is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/total-attorneys-internet-brands.png
layout: provider
modified: '2026-07-21'
name: Total Attorneys (Internet Brands)
nav: Providers
network: true
overview: Total Attorneys (Internet Brands) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Marketing, Lead Generation, and Attorneys.
random_paper: 31
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/total-attorneys-internet-brands/total-attorneys-internet-brands-2026-09-02T163939.png
security:
- kind: domain-security
  name: Total Attorneys (Internet Brands) Domain Security
  slug: total-attorneys-internet-brands-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Total Attorneys (Internet Brands) Vulnerability Disclosure
  slug: total-attorneys-internet-brands-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: total-attorneys-internet-brands
tags:
- Company
- Legal
- Legal Marketing
- Lead Generation
- Attorneys
- Internet Brands
website: https://www.totalattorneys.com/
---
