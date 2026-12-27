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
  url: https://www.adastec.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adastec.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.adastec.com/company-contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adastec
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/600ad06ae00a6210fd3a2752/6508bba82a8174f84bc7f9ed_Website%20Privacy%20and%20Cookie%20Policy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adastec/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/adasteccorp
- group: auth
  href: https://artifacts.apis.io/adastec/security/adastec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adastec-domain-security.yml
- group: design
  href: https://artifacts.apis.io/adastec/conformance/adastec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adastec-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adastec/conformance/adastec-conformance.yml
  title: ''
  type: Compliance
  url: conformance/adastec-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/adastec/plans/adastec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adastec-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adastec/llms/adastec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adastec-llms.txt
- group: other
  href: https://artifacts.apis.io/adastec/privacy/adastec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adastec-privacy-policy.yml
coverage:
  checked: '2026-09-07'
  detail: ADASTEC markets an "Open API" as a component of flowride Cloud on its product page, but publishes no developer portal, API reference or contract of any kind — /developers, /api and /docs all 404 on adastec.com, there is no api. or docs. subdomain, the GitHub organization has zero public repositories, and the contact form is the only route to the platform.
  evidence:
  - status: 200
    url: https://www.adastec.com/flowride-ai
  - status: 404
    url: https://www.adastec.com/developers
  - status: 404
    url: https://www.adastec.com/api
  - status: 404
    url: https://www.adastec.com/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-09-07'
description: ADASTEC Corp. is an automated-driving software company headquartered in East Lansing, Michigan, with offices in Helmond, Netherlands and Istanbul, Turkey. It develops flowride.ai, an SAE Level-4 automated driving software and sensor platform for full-size commercial vehicles — factory-fitted electric buses and minibuses operated on pre-mapped public-road routes. The platform is organized as flowride Drive (the on-vehicle automation stack and HMI connector), flowride Cloud (central control, data storage, data sharing and what the company markets as an Open API) and flowride Apps (remote management, command and control, a passenger application and analytics). Deployments run with transit operators and bus OEM partners including Karsan, Beep and Applied Autonomy across the United States, Sweden, Norway, Finland, Germany, Switzerland, the Netherlands, Romania and Turkey. ADASTEC is a premium member of the Autoware Foundation. No public developer portal, API reference or machine-readable
  contract is published for the flowride Cloud API.
image: https://cdn.prod.website-files.com/600ad06ae00a6210fd3a2752/60215786b6466708c00a9abf_Adastec_Logo_onlyA256X256.png
layout: provider
modified: '2026-09-07'
name: Adastec
nav: Providers
network: true
overview: 'Adastec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Automated Driving, Public Transit, and Transportation.


  Adastec''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Adastec Plans Pricing
  plan_count: 0
  slug: adastec-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adastec/adastec-2026-10-11T092744.png
security:
- kind: domain-security
  name: Adastec Domain Security
  slug: adastec-domain-security
  summary_line: TLSv1.3 · HSTS
slug: adastec
tags:
- Company
- Autonomous Vehicles
- Automated Driving
- Public Transit
- Transportation
- Mobility
- Fleet Management
- Automotive
- Robotics
website: https://www.adastec.com/
---
