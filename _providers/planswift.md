---
access_model:
  confidence: low
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
- group: company
  title: ''
  type: Blog
  url: https://www.planswift.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.planswift.com/feed/
- group: auth
  href: https://artifacts.apis.io/planswift/security/planswift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planswift-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlanSwift
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planswift
- group: company
  title: ''
  type: Website
  url: https://www.planswift.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.constructconnect.com/planswift-developer-documentation-234
- group: commercial
  href: https://artifacts.apis.io/planswift/plans/planswift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planswift-plans-pricing.yml
created: '2026-07-04'
description: PlanSwift is Windows desktop takeoff and estimating software for construction estimators - turning digital plans (PDF/image/CAD) into measurable, countable, exportable material takeoffs and estimates across trades like roofing, concrete, earthwork, flooring, and electrical. PlanSwift is owned by ConstructConnect. IMPORTANT - PlanSwift does NOT publish a public web/REST API. Its developer surface is a desktop extensibility SDK embedded in the Windows application - OLE Automation (COM), an internal scripting engine, and a plugin/starter-pack model - exposed through a password-gated "Under-The-Hood" (U-T-H) tab enabled by contacting ConstructConnect (takeoff@constructconnect.com). The public SDK examples on GitHub target PlanSwift9 and are written in Pascal (2008) and Visual Basic (2010). There is no documented HTTPS base URL, no API keys/OAuth token surface, and no web endpoints to model - this entry is an honest stub reflecting a desktop-plugin/COM SDK, not a web API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/planswift.png
layout: provider
modified: '2026-10-06'
name: PlanSwift
nav: Providers
network: true
overview: 'PlanSwift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Takeoff, Estimating, Desktop Software, and Plugin SDK.


  PlanSwift''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: PlanSwift Plans Pricing
  plan_count: 2
  slug: planswift-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 6
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planswift/planswift-2026-09-02T151428.png
security:
- kind: domain-security
  name: PlanSwift Domain Security
  slug: planswift-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: planswift
tags:
- Construction
- Takeoff
- Estimating
- Desktop Software
- Plugin SDK
- OLE Automation
- COM
- Scripting
- Construct Connect
- No Public Web API
website: https://www.planswift.com
---
