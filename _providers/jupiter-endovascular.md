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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jupiter-endovascular/security/jupiter-endovascular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupiter-endovascular-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jupiterendo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jupiterendo.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/jupiter-endovascular/privacy/jupiter-endovascular-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jupiter-endovascular-privacy-policy.yml
coverage:
  checked: '2026-08-23'
  detail: Jupiter Endovascular is a pre-commercial clinical-stage manufacturer of a physical Class III catheter device (the Vertex Pulmonary Embolectomy System, in the SPIRARE I and II trials) — software is not the product, and the only web property is a SiteGround-hosted WordPress marketing site at jupiterendo.com that answers every path, including a deliberately bogus control path, with an identical 202 sg-captcha interstitial; there is no GitHub organization, no package on npm or PyPI, and the api/developer/docs subdomains all wildcard to a NameBright parking host rather than to any developer surface.
  evidence:
  - status: 202
    url: https://jupiterendo.com/openapi.json
  - status: 202
    url: https://jupiterendo.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/jupiter-endovascular
  - status: 404
    url: https://registry.npmjs.org/jupiter-endovascular
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: Jupiter Endovascular, Inc. is a privately held medical technology company headquartered in Menlo Park, California, developing Endoportal Control, a platform technology that fixes a flexibly navigated endoportal device into a stable state inside the vasculature so a catheter-based intervention can be delivered with the precision and control of direct surgical access. Its lead product is the Vertex Pulmonary Embolectomy System for acute pulmonary embolism, evaluated in the SPIRARE I first-in-human study (NCT06571760) and the FDA-approved SPIRARE II U.S. pivotal study. The company exited stealth with $21M and later closed an oversubscribed Series B surpassing its $40M target, led by Sonder Capital. Jupiter Endovascular is a pre-commercial clinical-stage device manufacturer and publishes no developer program, no API, and no machine-readable interface of any kind.
layout: provider
modified: '2026-08-23'
name: Jupiter Endovascular
nav: Providers
network: true
overview: Jupiter Endovascular is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Technology, Healthcare, and Interventional Cardiology.
random_paper: 23
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jupiter-endovascular/jupiter-endovascular-2026-09-02T150003.png
security:
- kind: domain-security
  name: Jupiter Endovascular Domain Security
  slug: jupiter-endovascular-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jupiter-endovascular
tags:
- Company
- Medical Devices
- Medical Technology
- Healthcare
- Interventional Cardiology
- Pulmonary Embolism
- Clinical Trials
website: https://jupiterendo.com/
---
