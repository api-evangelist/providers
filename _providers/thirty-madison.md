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
- group: auth
  href: https://artifacts.apis.io/thirty-madison/security/thirty-madison-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thirty-madison-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://thirtymadison.com/security
- group: auth
  href: https://artifacts.apis.io/thirty-madison/security/thirty-madison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirty-madison-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://thirtymadison.com
created: '2026-07-17'
description: Thirty Madison is a US direct-to-consumer telehealth and digital-health company founded in 2017 and headquartered in New York City. It operates a family of condition-focused virtual care brands, including Keeps (hair loss), Cove (migraine), Facet (dermatology), and Nurx (sexual and reproductive health), pairing online medical consultations with mail-order pharmacy fulfillment; the company merged with Nurx in 2022. Thirty Madison publishes no public developer API program, so this profile captures its public security-disclosure and domain-security posture rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thirty-madison.png
layout: provider
modified: '2026-07-21'
name: Thirty Madison
nav: Providers
network: true
overview: Thirty Madison is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Direct to Consumer.
random_paper: 28
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thirty-madison/thirty-madison-2026-09-02T163540.png
security:
- kind: domain-security
  name: Thirty Madison Domain Security
  slug: thirty-madison-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Thirty Madison Vulnerability Disclosure
  slug: thirty-madison-vulnerability-disclosure
  summary_line: no policy recorded
slug: thirty-madison
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Direct to Consumer
- Pharmacy
website: http://thirtymadison.com
---
