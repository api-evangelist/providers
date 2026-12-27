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
  url: https://www.ezcater.com/lunchrush/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ezcater.com/lunchrush/feed/
- group: company
  title: ''
  type: Website
  url: https://www.ezcater.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ezcater.com/lunchrush
- group: operate
  title: ''
  type: Support
  url: https://help.ezcater.io/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ezcater.io/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ezcater.com/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ezcater.com/privacy_policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.ezcater.com/
- group: auth
  title: ''
  type: Compliance
  url: https://security.ezcater.com/
- group: auth
  href: https://artifacts.apis.io/ezcater/security/ezcater-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezcater-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ezcater/llms/ezcater-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezcater-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ezcater/terms/ezcater-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ezcater-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ezcater/privacy/ezcater-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ezcater-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ezcater/compliance/ezcater-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ezcater-compliance.yml
- group: other
  href: https://artifacts.apis.io/ezcater/eligibility/ezcater-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ezcater-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ezcater/ai-preferences/ezcater-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ezcater-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ezcater/data-license/ezcater-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ezcater-data-license.yml
created: '2026-07-17'
description: 'ezCater is a corporate and workplace catering marketplace that connects businesses with a nationwide network of local restaurants and caterers. Founded in 2007 and headquartered in Boston, the platform lets organizations order food online for meetings, events, and recurring team meals, and layers workplace-food management on top: meal programs, per-team and per-location spend controls, group ordering, delivery coordination, and centralized invoicing and reporting. ezCater serves companies of every size across the United States and is backed by ICONIQ Capital, Insight Partners, Lightspeed Venture Partners, and the SoftBank Vision Fund. The company does not publish a public developer API; integrations are arranged through its enterprise and partner sales channels. This API Evangelist profile tracks the company''s public developer, security, and trust surface.'
image: https://www.ezcater.com/wp-content/themes/ezcater/assets/images/ezcater-logo.svg
layout: provider
modified: '2026-10-06'
name: ezCater
nav: Providers
network: true
overview: 'ezCater is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Catering, Food, and Food Delivery.


  ezCater''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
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
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/ezcater/ezcater-2026-07-25T214051.png
security:
- kind: domain-security
  name: ezCater Domain Security
  slug: ezcater-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ezCater Trust Center
  slug: ezcater-trust-center
  summary_line: PCI DSS, SOC 2, CAIQ-Lite, SIG Lite, HECVAT
slug: ezcater
tags:
- Company
- Marketplace
- Catering
- Food
- Food Delivery
- Corporate Catering
- Restaurant
- Workplace
- E-Commerce
website: https://www.ezcater.com/
---
