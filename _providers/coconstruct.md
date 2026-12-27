---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/coconstruct/security/coconstruct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coconstruct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coconstruct.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.coconstruct.com
- group: other
  title: ''
  type: APIOverview
  url: https://www.coconstruct.com/developers
- group: operate
  title: ''
  type: Support
  url: https://coconstruct.com/support
- group: learn
  title: ''
  type: Learn
  url: https://www.coconstruct.com/learn-construction-software
- group: operate
  title: ''
  type: Migration
  url: https://coconstruct.com/migration
- group: operate
  title: ''
  type: MigrationTiming
  url: https://coconstruct.com/when-to-migrate
- group: other
  title: ''
  type: JoinedBuildertrend
  url: https://www.coconstruct.com/updates/coconstruct-has-joined-the-buildertrend-family
- group: operate
  title: ''
  type: AcquisitionPressRelease
  url: https://buildertrend.com/press-releases/coconstruct-acquisition/
- group: company
  title: ''
  type: AcquisitionBlog
  url: https://buildertrend.com/blog/acquisition-coconstruct-software/
- group: other
  title: ''
  type: ParentCompany
  url: https://buildertrend.com
- group: start
  title: ''
  type: Login
  url: https://coconstruct.com/app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildertrend.com/privacy-policy/
created: '2026-05-25'
description: CoConstruct is a residential construction management software platform originally founded in 2005 in Charlottesville, Virginia by Donny Wyatt to help custom home builders and remodelers manage projects, budgets, selections, client communications, scheduling, and financial workflows in a single web and mobile application. The product served thousands of custom builders across the United States and was paired with CBUSA, a homebuilder group purchasing organization CoConstruct previously acquired. On February 24, 2021, CoConstruct was acquired by Buildertrend of Omaha, Nebraska, with growth funding from Bain Capital Tech Opportunities, HGGC, and Serent Capital, creating a combined company serving 23,000+ clients, 1.1M+ users, and $200B+ in annual construction project value. By 2022 Buildertrend had merged the two products into a single unified Buildertrend platform and migrated CoConstruct customers off the legacy product. CoConstruct historically operated a developer portal at
  developer.coconstruct.com exposing APIs for project, financial, and scheduling data, but as of the merger CoConstruct has paused new API development — "we are not establishing new API endpoints or connecting additional users to existing endpoints" — and the developer portal now redirects to a static notice page. Existing API connections are reportedly maintained but no public OpenAPI specification, SDK, or open-source release is published. Net-new integration work is directed to Buildertrend's own platform and partner program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coconstruct.png
layout: provider
modified: '2026-05-25'
name: CoConstruct
nav: Providers
network: true
overview: 'CoConstruct is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Residential Construction, Custom Home Builders, Remodelers, and Construction Management.


  CoConstruct''s developer surface includes support and 13 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coconstruct/coconstruct-2026-06-20T174647.png
security:
- kind: domain-security
  name: CoConstruct Domain Security
  slug: coconstruct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coconstruct
tags:
- Construction
- Residential Construction
- Custom Home Builders
- Remodelers
- Construction Management
- Project Management
- Estimating
- Scheduling
- Client Collaboration
- Construction Financials
- Software-as-a-Service
- Buildertrend
website: https://www.coconstruct.com
---
