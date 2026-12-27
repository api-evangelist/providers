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
  type: Website
  url: https://sxd.ai/
- group: company
  title: ''
  type: Blog
  url: https://sxd-ai.com/diary
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sxd.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sxd.ai/privacy
- group: agent
  href: https://artifacts.apis.io/sxd/well-known/sxd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sxd-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sxd/well-known/sxd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sxd-security.txt
- group: auth
  title: ''
  type: Security
  url: https://sxd.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/sxd/security/sxd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sxd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sxd/security/sxd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sxd-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sxd/terms/sxd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sxd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sxd/privacy/sxd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sxd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sxd/eligibility/sxd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sxd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sxd/data-license/sxd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sxd-data-license.yml
created: '2026-07-17'
description: SXD is a New York-based design-technology company founded in 2022 that uses patented artificial intelligence to generate zero-waste apparel patterns for the fashion industry. Its SXD AI platform transforms a sketch or design concept into production-ready patterns that eliminate fabric waste before the first cut, and the company reports up to 69% material savings across more than 35 brand and manufacturing partners. SXD has been recognized with the Global Change Award and a top prize at the SXSW Pitch competition, and is backed by Initialized Capital. SXD does not currently publish a public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sxd.png
layout: provider
modified: '2026-07-21'
name: SXD
nav: Providers
network: true
overview: 'SXD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Fashion, Sustainability, and Artificial Intelligence.


  SXD''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sxd/sxd-2026-09-02T161430.png
security:
- kind: domain-security
  name: SXD Domain Security
  slug: sxd-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SXD Vulnerability Disclosure
  slug: sxd-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sxd
tags:
- Company
- Enterprise Saas
- Fashion
- Sustainability
- Artificial Intelligence
- Design
- Apparel
- Manufacturing
website: https://sxd.ai/
---
