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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/atkore/security/atkore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atkore-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atkore
- group: company
  title: ''
  type: Website
  url: https://www.atkore.com/
- group: company
  title: ''
  type: Investors
  url: https://investors.atkore.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.atkore.com/
- group: other
  title: ''
  type: Resources
  url: https://www.atkore.com/Home/Resources
- group: operate
  title: ''
  type: Support
  url: https://www.atkore.com/Home/Support
created: '2026-05-04'
description: Atkore is a manufacturer of electrical conduit, cable management systems, metal framing, and other safety and infrastructure products used in commercial, industrial, and residential construction. The company offers several end-user technical tools, including the Atkore BIM Toolbar (a Revit plugin), Atkore Virtual 3D, and an online Hanger Configurator, but does not expose a public REST API or self-service developer portal at this time.
features:
- description: Free Revit plugin for placing Atkore products into building information models.
  name: Atkore BIM Toolbar
- description: Virtualized 3D application environment for product visualization and design.
  name: Atkore Virtual 3D
- description: Online configurator that generates BOMs and Revit families for hanger assemblies.
  name: Hanger Configurator
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atkore.png
layout: provider
modified: '2026-05-04'
name: Atkore
nav: Providers
network: true
overview: 'Atkore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include BIM, Cable Management, Conduit, Construction, and Electrical.


  Atkore''s developer surface includes support and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.52
  coverage:
    artifact_dirs: 4
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atkore/atkore-2026-06-20T172521.png
security:
- kind: domain-security
  name: Atkore Domain Security
  slug: atkore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atkore
tags:
- BIM
- Cable Management
- Conduit
- Construction
- Electrical
- Manufacturing
- Raceway
website: https://www.atkore.com/
---
