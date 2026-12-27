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
  href: https://artifacts.apis.io/planera/security/planera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/planera/security/planera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planera-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.planera.io/
- group: company
  title: ''
  type: Website
  url: https://planera.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://planera.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.planera.io
- group: start
  title: ''
  type: Login
  url: https://app.planera.io
- group: operate
  title: ''
  type: Support
  url: https://help.planera.io/en/
- group: company
  title: ''
  type: Blog
  url: https://planera.io/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planera.io/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planera.io/privacypolicy
- group: commercial
  href: https://artifacts.apis.io/planera/terms/planera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planera/privacy/planera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planera/compliance/planera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/planera-compliance.yml
- group: other
  href: https://artifacts.apis.io/planera/eligibility/planera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/planera/data-license/planera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/planera-data-license.yml
created: '2026-07-17'
description: Planera is a modern construction scheduling platform for builders and general contractors, purpose-built around the Critical Path Method (CPM). It lets teams build, manage, and optimize project schedules through a visual, collaborative interface with drag-and-drop editing, a digital whiteboard (Canvas), Gantt views, DCMA quality checks, resource planning, and an AI scheduling assistant (Manny) for scenario analysis and risk identification. Planera spans pursuits, preconstruction, operations, and enterprise portfolio management, offers an iPad field app, and integrates with Procore, Autodesk, Primavera P6, and Microsoft Project. The company is SOC 2 Type 2 and SOC 3 certified and is backed by Sierra Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/planera.png
layout: provider
modified: '2026-07-20'
name: Planera
nav: Providers
network: true
overview: 'Planera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction Technology, Construction, Scheduling, and Project Management.


  Planera''s developer surface includes pricing, signup flow, support, engineering blog, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planera/planera-2026-09-02T151404.png
security:
- kind: domain-security
  name: Planera Domain Security
  slug: planera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Planera Trust Center
  slug: planera-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, SOC 3
slug: planera
tags:
- Company
- Construction Technology
- Construction
- Scheduling
- Project Management
- Preconstruction
- CPM
website: https://planera.io/
---
