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
- group: auth
  href: https://artifacts.apis.io/actnano/security/actnano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actnano-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/actnano/llms/actnano-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actnano-llms.txt
- group: company
  title: ''
  type: Website
  url: https://actnano.com/
- group: operate
  title: ''
  type: Support
  url: https://actnano.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://actnano.com/articles/
- group: company
  title: ''
  type: News
  url: https://actnano.com/news/
- group: operate
  title: ''
  type: PressReleases
  url: https://actnano.com/press/
- group: operate
  title: ''
  type: FAQ
  url: https://actnano.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://actnano.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://actnano.com/terms-and-conditions/
- group: company
  title: ''
  type: Investors
  url: https://actnano.com/investors/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/advanced-consulting-technologies-inc-/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCva2fDHgJ2fjAd5jdbHKKQw
- group: commercial
  href: https://artifacts.apis.io/actnano/terms/actnano-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actnano-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actnano/privacy/actnano-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actnano-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/actnano/eligibility/actnano-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actnano-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/actnano/data-license/actnano-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/actnano-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: actnano manufactures PFAS-free protective nanocoatings for circuit boards — a chemicals and materials product with no software offering; its entire WordPress site is product, safety-data-sheet and press content, and no api./developer./docs./portal. subdomain resolves in DNS.
  evidence:
  - status: 404
    url: https://actnano.com/developers
  - status: 404
    url: https://actnano.com/openapi.json
  - status: 404
    url: https://actnano.com/.well-known/agent-card.json
  - status: 404
    url: https://actnano.com/llms.txt
  - status: 200
    url: https://actnano.com/contact-us/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'actnano, Inc. is a Massachusetts-based advanced materials company that develops and manufactures PFAS-free protective nanocoatings for electronics. Its flagship Advanced nanoGUARD technology is a gel-state, 100% fluorine-free conformal coating applied to printed circuit board assemblies, connectors, antennas, LEDs and high-heat-generating components, delivering up to IPx8 moisture and condensation protection without trapping heat or degrading signal integrity. Founded in 2012 and headquartered in Cambridge, Massachusetts, with a Munich center of excellence and operations in Mexico and Japan, actnano serves mobility and automotive electronics, consumer electronics, AI and data-center infrastructure, solar, industrial electronics, medical devices and optical anti-fog applications. The company states REACH and RoHS compliance and ISO 9001:2015 certification, and is backed by BMW i Ventures, Porsche Ventures and Emerald Technology Ventures. actnano is a materials manufacturer:
  it publishes no public developer program, API, or machine-readable API contract.'
image: https://actnano.com/wp-content/uploads/2023/03/asset-3-2-x-1-new.png
layout: provider
modified: '2026-08-06'
name: actnano
nav: Providers
network: true
overview: 'actnano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Materials, Nanotechnology, Coatings, and Electronics Manufacturing.


  actnano''s developer surface includes support, engineering blog, product news, FAQ, YouTube channel, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/actnano/actnano-2026-08-07T160857.png
security:
- kind: domain-security
  name: actnano Domain Security
  slug: actnano-domain-security
  summary_line: TLSv1.3 · DMARC
slug: actnano
tags:
- Company
- Advanced Materials
- Nanotechnology
- Coatings
- Electronics Manufacturing
- Automotive
- Consumer Electronics
- Data Center Infrastructure
- Solar
- Medical Devices
- Manufacturing
website: https://actnano.com/
---
