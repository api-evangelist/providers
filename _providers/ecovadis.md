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
api_count: 4
apis:
- description: 'The EcoVadis API serves as a pivotal link, connecting your systems, applications, or platforms with EcoVadis'' vast repository of sustainability insights. Its primary function is facilitating seamless '
  name: EcoVadis API
  slug: ecovadis-api
- description: EcoVadis partner connector API enables integration with partner procurement and supply chain platforms to share sustainability rating data.
  name: EcoVadis Partner Connector API
  slug: ecovadis-partner-connector-api
- description: The EcoVadis Marketplace API is a specialized instrument crafted to exchange mission-critical sustainability information seamlessly, transmitting ratings summary data and medal information in real-tim
  name: EcoVadis Marketplace API
  slug: ecovadis-marketplace-api
- description: The EcoVadis Enterprise API enables enterprises to seamlessly incorporate EcoVadis sustainability ratings, carbon evaluations and IQ risk data directly into their procurement and supply chain systems.
  name: EcoVadis Sustainability Ratings, Carbon and IQ API
  slug: ecovadis-sustainability-ratings-carbon-and-iq-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/ecovadis/security/ecovadis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ecovadis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ecovadis/security/ecovadis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecovadis-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EcovadisCode
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ecovadis
- group: company
  title: ''
  type: Website
  url: https://ecovadis.com/
- group: operate
  title: ''
  type: Support
  url: https://support.ecovadis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecovadis.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ecovadis.com/terms-conditions/
- group: company
  title: ''
  type: Blog
  url: https://ecovadis.com/blog/
- group: agent
  href: https://artifacts.apis.io/ecovadis/llms/ecovadis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecovadis-llms.txt
- group: agent
  href: https://artifacts.apis.io/ecovadis/well-known/ecovadis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecovadis-well-known.yml
- group: build
  href: https://artifacts.apis.io/ecovadis/packages/ecovadis-packages.yml
  title: ''
  type: Packages
  url: packages/ecovadis-packages.yml
- group: other
  href: https://artifacts.apis.io/ecovadis/privacy/ecovadis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecovadis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecovadis/compliance/ecovadis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ecovadis-compliance.yml
created: '2024-12-25'
description: Ecovadis is a global leader in providing sustainability ratings and performance improvement tools for companies looking to assess and improve their environmental and social practices. Their platform helps organizations evaluate the sustainability performance of their suppliers, partners, and vendors, enabling them to make more informed decisions when it comes to selecting business partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecovadis.png
layout: provider
modified: '2026-07-25'
name: Ecovadis
nav: Providers
network: true
overview: 'Ecovadis is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Environment, Ratings, and Sustainability.


  Ecovadis'' developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 12.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecovadis/ecovadis-2026-07-25T212809.png
security:
- kind: domain-security
  name: Ecovadis Domain Security
  slug: ecovadis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ecovadis Trust Center
  slug: ecovadis-trust-center
  summary_line: ISO 27001
slug: ecovadis
tags:
- Business
- Environment
- Ratings
- Sustainability
website: https://ecovadis.com/
---
