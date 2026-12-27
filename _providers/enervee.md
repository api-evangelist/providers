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
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.enervee.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://enervee.com
- group: company
  title: ''
  type: Blog
  url: https://www.enervee.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.enervee.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enervee.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enervee.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.enervee.com/disclosure
- group: auth
  href: https://artifacts.apis.io/enervee/security/enervee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enervee-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.enervee.com
- group: auth
  href: https://artifacts.apis.io/enervee/security/enervee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enervee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/enervee/security/enervee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enervee-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/enervee/terms/enervee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enervee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enervee/privacy/enervee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enervee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enervee/compliance/enervee-compliance.yml
  title: ''
  type: Attestations
  url: compliance/enervee-compliance.yml
- group: other
  href: https://artifacts.apis.io/enervee/eligibility/enervee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enervee-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/enervee/data-license/enervee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enervee-data-license.yml
created: '2026-07-17'
description: Enervee operates an AI-powered white-label marketplace platform that helps utilities and government energy programs scale energy efficiency across 39 million-plus households in North America. Its stack spans a utility-branded online store for efficient appliances and equipment across 40-plus product categories (HVAC, water heaters, heat pumps, smart thermostats, EV chargers), the Enervee Score - a proprietary 0-100 energy-efficiency rating updated daily - Eco Financing embedded lending at checkout through national bank partners, and Instant Rebates that automatically stack utility, government, and manufacturer incentives at checkout. Enervee is a portfolio company of Obvious Ventures. No public developer API or documentation surface is currently published; this profile captures the company's public security, trust, and identity posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enervee.png
layout: provider
modified: '2026-10-06'
name: Enervee
nav: Providers
network: true
overview: 'Enervee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Efficiency, Marketplace, and Utilities.


  Enervee''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 13.2
      score: 22.3
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enervee/enervee-2026-07-25T213339.png
security:
- kind: domain-security
  name: Enervee Domain Security
  slug: enervee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Enervee Vulnerability Disclosure
  slug: enervee-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Enervee Trust Center
  slug: enervee-trust-center
  summary_line: SOC 2 Type II, CCPA
slug: enervee
tags:
- Company
- Energy
- Energy Efficiency
- Marketplace
- Utilities
- Sustainability
- Climate
- Embedded Finance
website: https://enervee.com
---
