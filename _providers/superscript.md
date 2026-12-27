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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: http://gosuperscript.com
- group: company
  title: ''
  type: Blog
  url: https://gosuperscript.com/news-and-resources/
- group: operate
  title: ''
  type: Support
  url: https://gosuperscript.com/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gosuperscript.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gosuperscript.com/website-terms-of-use/
- group: auth
  href: https://artifacts.apis.io/superscript/security/superscript-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superscript-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/superscript/terms/superscript-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superscript-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superscript/privacy/superscript-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superscript-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superscript/eligibility/superscript-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superscript-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superscript/ai-preferences/superscript-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superscript-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superscript/data-license/superscript-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superscript-data-license.yml
created: '2026-07-17'
description: Superscript is a UK- and Netherlands-based business insurance provider offering flexible, subscription-based cover for small and growing businesses, sole traders, landlords, and larger enterprises. Its product range spans public and employers' liability, professional indemnity, cyber insurance, landlord insurance, and industry-specific policies, sold direct and through a broker channel. Superscript was surfaced as a portfolio company of Seedcamp and added to the API Evangelist network. As of this enrichment pass it publishes no public API, developer portal, or programmatic integration surface; this profile captures its public web identity and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superscript.png
layout: provider
modified: '2026-07-21'
name: Superscript
nav: Providers
network: true
overview: 'Superscript is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Business Insurance, Insurtech, and Cyber Insurance.


  Superscript''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superscript/superscript-2026-09-02T161254.png
security:
- kind: domain-security
  name: Superscript Domain Security
  slug: superscript-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superscript
tags:
- Company
- Insurance
- Business Insurance
- Insurtech
- Cyber Insurance
- Fintech
- United Kingdom
website: http://gosuperscript.com
---
