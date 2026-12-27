---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.evaneos.com/
- group: operate
  title: ''
  type: Support
  url: https://www.evaneos.com/about-us/contact/
- group: start
  title: ''
  type: Login
  url: https://www.evaneos.com/login
- group: company
  title: ''
  type: Blog
  url: https://tech.evaneos.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evaneos.com/evaneos/general-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evaneos.com/evaneos/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evaneos
- group: auth
  href: https://artifacts.apis.io/evaneos/well-known/evaneos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evaneos-security.txt
- group: agent
  href: https://artifacts.apis.io/evaneos/well-known/evaneos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evaneos-well-known.yml
- group: auth
  href: https://artifacts.apis.io/evaneos/security/evaneos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evaneos-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.evaneos.com/
- group: auth
  href: https://artifacts.apis.io/evaneos/security/evaneos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evaneos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evaneos/llms/evaneos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evaneos-llms.txt
- group: build
  href: https://artifacts.apis.io/evaneos/packages/evaneos-packages.yml
  title: ''
  type: Packages
  url: packages/evaneos-packages.yml
- group: commercial
  href: https://artifacts.apis.io/evaneos/plans/evaneos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evaneos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evaneos/rate-limits/evaneos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evaneos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evaneos/terms/evaneos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evaneos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evaneos/privacy/evaneos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evaneos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evaneos/eligibility/evaneos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evaneos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evaneos/ai-preferences/evaneos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evaneos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evaneos/data-license/evaneos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evaneos-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaneos/agent-callable
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaneos/cplugins
coverage:
  checked: '2026-08-17'
  detail: The only API Evaneos markets is a partner/affiliate product-feed API offered on request via partner.evaneos.net ("we can provide an API with multiple product feed options"), with no reference, no spec and no developer portal — developer.evaneos.com and docs.evaneos.com do not resolve, and www.evaneos.com/openapi.json returns 404.
  evidence:
  - status: 403
    url: https://partner.evaneos.net/marketing-partnerships/
  - status: 404
    url: https://www.evaneos.com/openapi.json
  - status: 200
    url: https://www.evaneos.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Evaneos is a French online marketplace for tailor-made travel, founded in 2009 and headquartered in Paris. It connects travelers directly with a curated, continuously-evaluated network of 600+ expert local travel agencies across 160+ destinations, who design fully customized itineraries. A certified B Corp since 2022, Evaneos champions an ethical model in which at least 85% of each trip's cost benefits local economies, and it has served more than 800,000 travelers at a 97% satisfaction rate. Backed by Partech, the company runs a coordinated vulnerability disclosure program but publishes no public product API — the only API it markets is a partner/affiliate product-feed API offered on request through partner.evaneos.net — while publishing a real llms.txt for AI agents; its GitHub organization hosts internal DevOps, security, and AI tooling.
image: https://images.prismic.io/evaneos/ad9Xa51ZCF7ETNBk_spenser-sembrat-zpMLd4VXlGk-unsplash-2.jpg?auto=format,compress&rect=0,425,6000,3150&w=1200&h=630
layout: provider
modified: '2026-08-17'
name: Evaneos
nav: Providers
network: true
overview: 'Evaneos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Travel, Tourism, and Tailor-Made Trips.


  Evaneos'' developer surface includes support, engineering blog, and 21 more developer resources.'
plans:
- name: Evaneos Plans Pricing
  plan_count: 0
  slug: evaneos-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Evaneos Rate Limits
  slug: evaneos-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evaneos/evaneos-2026-07-25T213708.png
security:
- kind: domain-security
  name: Evaneos Domain Security
  slug: evaneos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Evaneos Vulnerability Disclosure
  slug: evaneos-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: evaneos
tags:
- Company
- Marketplace
- Travel
- Tourism
- Tailor-Made Trips
- Local Agencies
- Sustainable Travel
- B Corp
- France
website: https://www.evaneos.com/
---
