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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.tryzenline.ai/
- group: company
  title: ''
  type: About
  url: https://www.tryzenline.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.tryzenline.ai/insights
- group: start
  title: ''
  type: SignUp
  url: https://www.tryzenline.ai/assortment-audit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryzenline.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryzenline.ai/privacy-notice
- group: operate
  title: ''
  type: Support
  url: mailto:hello@zenline.ch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenline-ag/
- group: auth
  href: https://artifacts.apis.io/zenline-ai/conformance/zenline-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/zenline-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/zenline-ai/conformance/zenline-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenline-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zenline-ai/security/zenline-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenline-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zenline-ai/terms/zenline-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenline-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenline-ai/privacy/zenline-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenline-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenline-ai/eligibility/zenline-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenline-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zenline-ai/ai-preferences/zenline-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zenline-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zenline-ai/data-license/zenline-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenline-ai-data-license.yml
created: '2026-07-17'
description: Zenline AI (Zenline GmbH / Zenline AG) is a Swiss assortment-intelligence platform for retail category teams. It blends public market data with a retailer's own product data to recommend pricing, product consolidation, and new-product launches, surfacing market white spots, sell-out trends, substitutes and variants so category managers can improve margin and portfolio performance across omni-channel retail. Backed by Seedcamp and used by European retailers including Otto Group, Conrad Electronic, Lapeyre and Fressnapf/Das Futterhaus. ISO 27001 certified. As of this enrichment pass Zenline publishes no public API, developer portal, SDKs, or MCP server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenline-ai.png
layout: provider
modified: '2026-07-21'
name: Zenline AI
nav: Providers
network: true
overview: 'Zenline AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Artificial Intelligence, Assortment Intelligence, and Category Management.


  Zenline AI''s developer surface includes engineering blog, signup flow, support, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 18.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenline-ai/zenline-ai-2026-09-02T171608.png
security:
- kind: domain-security
  name: Zenline AI Domain Security
  slug: zenline-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zenline-ai
tags:
- Company
- Retail
- Artificial Intelligence
- Assortment Intelligence
- Category Management
- Pricing
- Analytics
- E-Commerce
website: https://www.tryzenline.ai/
---
