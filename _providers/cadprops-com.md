---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/cadprops-com/plans/cadprops-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cadprops-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cadprops-com/llms/cadprops-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cadprops-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cadprops-com/hosts/cadprops-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cadprops-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cadprops-com/vendors/cadprops-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cadprops-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cadprops.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cadprops.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cadprops.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cadprops.com/press/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cadprops.com/guides/
- group: auth
  href: https://artifacts.apis.io/cadprops-com/security/cadprops-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cadprops-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cadprops.com/
- group: commercial
  href: https://artifacts.apis.io/cadprops-com/terms/cadprops-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cadprops-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cadprops-com/privacy/cadprops-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cadprops-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cadprops-com/eligibility/cadprops-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cadprops-com-eligibility.yml
coverage:
  checked: '2026-11-03'
  detail: The provider's documentation pages are human-readable HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract is published.
  evidence:
  - status: 404
    url: https://api.cadprops.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: CADProps provides a multi-format CAD viewer and online measurement tools. Users can quickly view and measure SolidWorks, NX, Inventor, CATIA, Parasolid X_T, SAT, JT, STEP, IGES, and mesh formats directly in the browser. The service also offers file conversion and sharing via link with optional password protection. It aims to simplify 3D model inspection and collaboration without installing specialized software.
image: https://www.cadprops.com/assets/social/cad-guest-workflow.png
layout: provider
modified: '2026-11-03'
name: CADProps
nav: Providers
network: true
overview: 'CADProps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CAD, Viewer, 3D, Measurements, and Conversion.


  CADProps'' developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: CADProps Plans Pricing
  plan_count: 3
  slug: cadprops-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cadprops-com/cadprops-com-2026-12-08T195138.png
security:
- kind: domain-security
  name: CADProps Domain Security
  slug: cadprops-com-domain-security
  summary_line: TLSv1.3
slug: cadprops-com
tags:
- CAD
- Viewer
- 3D
- Measurements
- Conversion
website: https://cadprops.com/
---
