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
  url: https://fundingsocieties.com
- group: start
  title: ''
  type: SignUp
  url: https://fundingsocieties.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://help.fundingsocieties.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fundingsocieties.com/en
- group: company
  title: ''
  type: Blog
  url: https://blog.fundingsocieties.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundingsocieties.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundingsocieties.com/privacy-notice
- group: agent
  href: https://artifacts.apis.io/funding-societies/llms/funding-societies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funding-societies-llms.txt
- group: auth
  href: https://artifacts.apis.io/funding-societies/security/funding-societies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funding-societies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/funding-societies/terms/funding-societies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/funding-societies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/funding-societies/privacy/funding-societies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/funding-societies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/funding-societies/eligibility/funding-societies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/funding-societies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/funding-societies/ai-preferences/funding-societies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/funding-societies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/funding-societies/data-license/funding-societies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/funding-societies-data-license.yml
created: '2026-07-17'
description: Funding Societies (known as Modalku in Indonesia) is Southeast Asia's largest unified SME digital finance platform, founded in 2015 and operating across Singapore, Indonesia, Malaysia, Thailand and Vietnam. It provides small and medium-sized enterprises with business financing — term loans, micro loans, revolving credit lines, invoice and trade financing — and offers retail and institutional investors the ability to fund those loans for a return. The group is licensed and regulated in its markets and is backed by investors including SoftBank Vision Fund, Sequoia, and SoftBank Ventures Asia. Funding Societies does not currently publish a public developer API or SDK program; this API Evangelist profile captures the company's public web properties and security posture. It will be upgraded if and when a public API surface is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/funding-societies.png
layout: provider
modified: '2026-07-19'
name: Funding Societies
nav: Providers
network: true
overview: 'Funding Societies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, SME Financing, and Investment.


  Funding Societies'' developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/funding-societies/funding-societies-2026-10-11T185343.png
security:
- kind: domain-security
  name: Funding Societies Domain Security
  slug: funding-societies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: funding-societies
tags:
- Company
- Fintech
- Lending
- SME Financing
- Investment
- Peer-to-Peer Lending
- Southeast Asia
website: https://fundingsocieties.com
---
