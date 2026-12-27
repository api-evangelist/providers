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
  type: BlogRSS
  url: https://www.svtrobotics.com/feed/
- group: auth
  href: https://artifacts.apis.io/svt-robotics/security/svt-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svt-robotics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/svt-robotics/lifecycle/svt-robotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/svt-robotics-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.svtrobotics.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.svtrobotics.com
- group: company
  title: ''
  type: Blog
  url: https://www.svtrobotics.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.svtrobotics.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.svtrobotics.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.svtrobotics.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.svtrobotics.com
- group: commercial
  href: https://artifacts.apis.io/svt-robotics/terms/svt-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/svt-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/svt-robotics/privacy/svt-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/svt-robotics-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/svt-robotics/ai-preferences/svt-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/svt-robotics-ai-preferences.yml
created: '2026-07-17'
description: SVT Robotics builds the SOFTBOT Platform, a software integration and orchestration foundation for warehouse automation and the supply chain. Founded in 2018 and headquartered in Norfolk, Virginia, the company lets enterprises connect industrial systems, robotics, AMRs, and warehouse management software through standardized, prebuilt SOFTBOT Connectors — reducing integration complexity and enabling real-time visibility, faster automation deployments, and a resilient data backbone for automation and AI. Customers include DHL Supply Chain, Barrett Distribution Centers, and the Hagen Group. The provider operates a developer documentation hub for the SOFTBOT integration API (docs.svtrobotics.com, currently password-protected) and a public status page; no public OpenAPI, SDK, or open API surface was discoverable at enrichment time.
image: https://www.svtrobotics.com/wp-content/themes/svt-2023/assets/img/SVT-Logo-Blue-JetStream.svg
layout: provider
modified: '2026-10-06'
name: SVT Robotics
nav: Providers
network: true
overview: 'SVT Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Robotics, Warehouse Automation, and Supply Chain.


  SVT Robotics'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/svt-robotics/svt-robotics-2026-09-02T161338.png
security:
- kind: domain-security
  name: SVT Robotics Domain Security
  slug: svt-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: svt-robotics
tags:
- Company
- Vertical Software
- Robotics
- Warehouse Automation
- Supply Chain
- Systems Integration
- Logistics
- Industrial Automation
website: https://www.svtrobotics.com
---
