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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Thrive IQ is Thrive Bioscience's live cell imaging analytics software platform; its product page states it provides "APIs and data export tools that meet the needs of computational biologists and mach
  name: Thrive IQ
  slug: thrive-iq
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/thrivebioscience/hosts/thrivebioscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thrivebioscience-hosts.yml
- group: other
  href: https://artifacts.apis.io/thrivebioscience/vendors/thrivebioscience-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thrivebioscience-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thrivebioscience/security/thrivebioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrivebioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thrivebio.com
- group: operate
  title: Contact Us
  type: Support
  url: https://www.thrivebio.com/contact/
- group: company
  title: Media, Resources & Events
  type: Blog
  url: https://www.thrivebio.com/media-events/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thrivebio.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thrive-bioscience-inc-/
coverage:
  checked: '2026-12-24'
  detail: The Thrive IQ product page says the platform provides APIs and data export tools, but thrivebio.com publishes no API reference, developer portal or contract (sitemap lists only product, about and contact pages), no spec answered on thrivebio.com or www.thrivebio.com, and api.thrivebio.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.thrivebio.com/product-thrive-iq/
  - status: 200
    url: https://www.thrivebio.com/page-sitemap.xml
  - status: 200
    url: https://thrivebio.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Thrive Bioscience, Inc. (Beverly, Massachusetts) builds automated live cell imaging and analytics systems. Its Thrive IQ software platform and the integrated CellAssist family of imagers (CellAssist 50 with an environmentally controlled incubator, and the CellAssist Benchtop Imager) capture label-free time series images of cells, colonies and organoids in culture and turn them into structured, ML/AI-ready phenotypic and morphological data sets for biologists and data scientists. No public developer API or documentation was found on its site.
image: https://www.thrivebio.com/wp-content/themes/thrive/assets/logo.svg
layout: provider
modified: '2026-12-24'
name: Thrive Bioscience
nav: Providers
network: true
overview: 'Thrive Bioscience is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Cell Imaging, and Laboratory Automation.


  Thrive Bioscience''s developer surface includes support, engineering blog, and 6 more developer resources.'
plans:
- name: Thrive Bioscience Plans Pricing
  plan_count: 0
  slug: thrivebioscience-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Thrive Bioscience Rate Limits
  slug: thrivebioscience-rate-limits
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 10.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thrive Bioscience Domain Security
  slug: thrivebioscience-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thrivebioscience
tags:
- Company
- Biotechnology
- Life Sciences
- Cell Imaging
- Laboratory Automation
- Image Analytics
- Machine Learning
website: https://thrivebio.com
---
