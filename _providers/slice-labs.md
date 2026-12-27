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
  href: https://artifacts.apis.io/slice-labs/security/slice-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slice-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sliceinsurance.com
- group: company
  title: ''
  type: LegacyWebsite
  url: https://slice.is
- group: other
  title: ''
  type: Product
  url: https://sliceinsurance.com/contractors-general-liability/
- group: other
  title: ''
  type: Platform
  url: https://sliceinsurance.com/slice-mind/
- group: company
  title: ''
  type: Blog
  url: https://blog.sliceinsurance.com
- group: company
  title: ''
  type: About
  url: https://sliceinsurance.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://sliceinsurance.com/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/slicelabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slice-labs-inc-
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/slice-labs
created: '2026-05-25'
description: Slice Labs is a New York-based insurtech company that operates as an insurance-as-a-service cloud platform provider. Founded in 2015 and publicly launched in 2016, Slice originally offered on-demand insurance products for the sharing economy (homeshare, rideshare, cyber) and then pivoted to offering its underlying digital insurer stack — branded Insurance Cloud Services (ICS) — to other carriers, MGAs, and brands. The ICS platform packages pricing, rating, licensing, real-time and automated underwriting, policy servicing, claims, and capacity into a cloud-hosted, API-embeddable subscription. The company's modern product surface focuses on 100% digital small-business insurance distributed through agents and partners (currently Contractors General Liability, with Commercial Real Estate and Excess Casualty announced as coming soon) on top of Slice Mind, an AI/ML, behavioral-science, and LLM-driven intelligence layer. Slice Labs publicly markets its platform as "fully embeddable
  via API," but the developer portal, OpenAPI specs, SDKs, and endpoint reference are not exposed on the open web — integration is gated behind a B2B carrier/partner relationship. The official GitHub organization (github.com/slicelabs) exists but is archived with zero public repositories, and there is no public developer.slice domain serving documentation. As a result this profile captures the company, product, and platform surface only; no OpenAPI, AsyncAPI, JSON Schema, Naftiko capability, plan, rate-limit, or FinOps artifact is generated here because none of the underlying contracts are publicly observable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slice-labs.png
layout: provider
modified: '2026-05-25'
name: Slice Labs
nav: Providers
network: true
overview: 'Slice Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Insurance As A Service, Insurance Cloud Services, and On Demand Insurance.


  Slice Labs'' developer surface includes engineering blog, GitHub presence, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 16.6
      score: 2.8
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slice-labs/slice-labs-2026-06-20T194028.png
security:
- kind: domain-security
  name: Slice Labs Domain Security
  slug: slice-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slice-labs
tags:
- Insurance
- Insurtech
- Insurance As A Service
- Insurance Cloud Services
- On Demand Insurance
- Small Business Insurance
- Underwriting
- Policy Administration
- Claims
- Ratings
- Embedded Insurance
- Behavioral Science
- Machine Learning
- LLM
website: https://sliceinsurance.com
---
