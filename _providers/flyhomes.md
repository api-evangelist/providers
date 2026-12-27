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
  url: https://flyhomes.com
- group: company
  title: ''
  type: Blog
  url: https://www.flyhomes.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://flyhomes.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flyhomes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyhomes.com/privacy
- group: agent
  href: https://artifacts.apis.io/flyhomes/llms/flyhomes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyhomes-llms.txt
- group: auth
  href: https://artifacts.apis.io/flyhomes/security/flyhomes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyhomes-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/flyhomes/terms/flyhomes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flyhomes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flyhomes/privacy/flyhomes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flyhomes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flyhomes/eligibility/flyhomes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flyhomes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flyhomes/ai-preferences/flyhomes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flyhomes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flyhomes/data-license/flyhomes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flyhomes-data-license.yml
created: '2026-07-17'
description: Flyhomes is a Bellevue, Washington-based real estate and mortgage financial technology company whose Buy Before You Sell platform lets homebuyers purchase a new home before selling their existing one. Its products—Flyhomes Cash Offer, Instant Equity, and Guaranteed Backup Contract—turn financing into competitive cash-like offers, unlock home equity without requiring a prior sale, and reduce a buyer's debt-to-income ratio so they can qualify for larger loans and move only once. Flyhomes reaches homebuyers through a network of in-network loan officers and real estate agents and also operates an AI-powered home search portal. Flyhomes does not currently publish a public developer API; this profile captures its identity, discovery surface (llms.txt), and domain-security posture.
image: https://flyhomes.com/fh-favicon.png
layout: provider
modified: '2026-07-19'
name: FlyHomes
nav: Providers
network: true
overview: 'FlyHomes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Mortgage, and Lending.


  FlyHomes'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyhomes/flyhomes-2026-07-25T214857.png
security:
- kind: domain-security
  name: FlyHomes Domain Security
  slug: flyhomes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyhomes
tags:
- Company
- Real Estate
- PropTech
- Mortgage
- Lending
- Fintech
- Financial Services
- Home Buying
website: https://flyhomes.com
---
