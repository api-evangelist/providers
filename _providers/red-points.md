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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.redpoints.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.redpoints.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redpoints.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.redpoints.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redpoints.com/terms-and-conditions-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redpoints.com/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.redpoints.com/security-policy/
- group: agent
  href: https://artifacts.apis.io/red-points/llms/red-points-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-points-llms.txt
- group: agent
  href: https://artifacts.apis.io/red-points/well-known/red-points-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-points-well-known.yml
- group: auth
  href: https://artifacts.apis.io/red-points/security/red-points-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-points-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/red-points/terms/red-points-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/red-points-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/red-points/privacy/red-points-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/red-points-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/red-points/data-license/red-points-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/red-points-data-license.yml
created: '2026-07-17'
description: Red Points operates an AI-powered brand protection and anti-counterfeiting platform used by businesses to detect and remove counterfeits, unauthorized sellers, fake websites, social media impersonation, and digital piracy across more than 5,000 marketplaces, social networks, and app stores. Its software combines automated detection with enforcement and takedown workflows, domain monitoring, gray-market and unauthorized-seller blocking, ad-fraud detection, and revenue-recovery and litigation services. Red Points was surfaced as a portfolio company of Northzone and added to the API Evangelist network; it does not expose a public developer API or documented API surface as of this enrichment pass, so this profile captures the company's public web, legal, security, and llms.txt footprint rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-points.png
layout: provider
modified: '2026-10-06'
name: Red Points
nav: Providers
network: true
overview: 'Red Points is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Brand Protection, Anti-Counterfeiting, and Intellectual Property.


  Red Points'' developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/red-points/red-points-2026-09-02T153131.png
security:
- kind: domain-security
  name: Red Points Domain Security
  slug: red-points-domain-security
  summary_line: TLSv1.3 · DMARC
slug: red-points
tags:
- Company
- Enterprise
- Brand Protection
- Anti-Counterfeiting
- Intellectual Property
- Trust and Safety
- Anti-Piracy
- Cybersecurity
website: https://www.redpoints.com
---
