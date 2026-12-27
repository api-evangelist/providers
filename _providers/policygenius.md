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
  type: BlogRSS
  url: https://www.policygenius.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.policygenius.com
- group: company
  title: ''
  type: Blog
  url: https://www.policygenius.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.policygenius.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.policygenius.com/about/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.policygenius.com/about/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/policygenius
- group: auth
  href: https://artifacts.apis.io/policygenius/security/policygenius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/policygenius-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/policygenius/terms/policygenius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/policygenius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/policygenius/privacy/policygenius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/policygenius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/policygenius/eligibility/policygenius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/policygenius-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/policygenius/ai-preferences/policygenius-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/policygenius-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/policygenius/data-license/policygenius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/policygenius-data-license.yml
created: '2026-07-17'
description: Policygenius is an independent online insurance marketplace and licensed brokerage founded in 2014 by Jennifer Fitzgerald and Francois de Lame and headquartered in New York City. The platform lets consumers compare quotes, get unbiased expert advice, and buy life, disability, homeowners, auto, and renters insurance across dozens of carriers, and it operates Policygenius Pro, a turnkey life-insurance fulfillment platform for financial advisors, agents, banks, and credit unions. Policygenius was acquired by Zinnia (an Eldridge company) in 2023. It was surfaced in the API Evangelist network as a portfolio company of Norwest Venture Partners. As of this enrichment pass Policygenius publishes no public developer API, developer portal, or SDK; its GitHub organization hosts internal tooling and forks only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/policygenius.png
layout: provider
modified: '2026-10-06'
name: Policygenius
nav: Providers
network: true
overview: 'Policygenius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Life Insurance, and Marketplace.


  Policygenius'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/policygenius/policygenius-2026-09-02T151646.png
security:
- kind: domain-security
  name: Policygenius Domain Security
  slug: policygenius-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: policygenius
tags:
- Company
- Insurance
- Insurtech
- Life Insurance
- Marketplace
- Comparison
- Financial Services
- Consumer
website: https://www.policygenius.com
---
