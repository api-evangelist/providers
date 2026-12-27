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
  type: Website
  url: https://www.abbelight.com/
- group: operate
  title: ''
  type: Support
  url: https://www.abbelight.com/customer-care/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abbelight.com/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abbelight.com/data-policy/
- group: agent
  href: https://artifacts.apis.io/abbelight/llms/abbelight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abbelight-llms.txt
- group: auth
  href: https://artifacts.apis.io/abbelight/security/abbelight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abbelight-domain-security.yml
- group: other
  href: https://artifacts.apis.io/abbelight/privacy/abbelight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abbelight-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: Abbelight sells super-resolution microscopes, consumables and the desktop SAFe Neo analysis suite through account executives and a WooCommerce shop; its entire 26-page WordPress site contains no developer, API, SDK or integration page, and the only machine-readable surface on any host it controls is the default WordPress REST API at shop.abbelight.com/wp-json/, which returns 401 rest_not_logged_in to anonymous callers.
  evidence:
  - status: 404
    url: https://www.abbelight.com/openapi.json
  - status: 404
    url: https://www.abbelight.com/llms.txt
  - status: 404
    url: https://www.abbelight.com/.well-known/agent-card.json
  - status: 401
    url: https://shop.abbelight.com/wp-json/
  - status: 200
    url: https://api.github.com/orgs/abbelight
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: Abbelight is a French bioimaging company founded in 2016 and headquartered in Cachan, near Paris, that designs and manufactures single-molecule localization microscopy (SMLM) and nanoscopy instrumentation. Its modular SAFe platform — SAFe Excitation, SAFe Detection and the SAFe Nexus optronic control bay — mounts on the camera port of any inverted microscope and upgrades it from diffraction-limited widefield and TIRF imaging to super-resolution techniques including STORM, PALM, DNA-PAINT and spectral demixing. The company also ships the Smart Flow automated sample-preparation system, ready-to-use staining and buffer kits, and the SAFe Neo software suite for 3D quantitative analysis and visualization of localization data. Abbelight sells through account executives and a consumables webshop, and raised a Series B led by AVANT BIO in January 2026. As of this profile it publishes no public API, SDK, developer portal or machine-readable specification.
image: https://www.abbelight.com/wp-content/themes/abbelight/assets/images/svg/abbelight_black.svg
layout: provider
modified: '2026-09-05'
name: Abbelight
nav: Providers
network: true
overview: 'Abbelight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bioimaging, Microscopy, Nanoscopy, and Super Resolution.


  Abbelight''s developer surface includes support and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abbelight/abbelight-2026-10-11T092414.png
security:
- kind: domain-security
  name: Abbelight Domain Security
  slug: abbelight-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: abbelight
tags:
- Company
- Bioimaging
- Microscopy
- Nanoscopy
- Super Resolution
- Scientific Instruments
- Life Sciences
- Laboratory
- Medical Devices
- France
website: https://www.abbelight.com/
---
