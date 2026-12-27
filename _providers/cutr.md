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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/cutr/llms/cutr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cutr-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cutr/plans/cutr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cutr-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cutr/well-known/cutr-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cutr-help-security.txt
- group: agent
  href: https://artifacts.apis.io/cutr/well-known/cutr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cutr-well-known.yml
- group: other
  href: https://artifacts.apis.io/cutr/hosts/cutr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cutr-hosts.yml
- group: build
  href: https://artifacts.apis.io/cutr/integrations/cutr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cutr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cutr/vendors/cutr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cutr-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.cutr.ai/
- group: auth
  href: https://artifacts.apis.io/cutr/security/cutr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cutr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cutr.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.cutr.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.cutr.ai/en/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cutr.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.cutr.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cutr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cutr.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cutr/
created: '2026-12-15'
description: Cutr is an Amsterdam-based, Y Combinator-backed (Winter 2022) manufacturing platform for wood and interior production. Customers such as interior designers, design-and-build firms, construction projects and product makers upload designs and get quotes, and Cutr routes the work to its network of manufacturing partners for CNC milling, sawing, edgebanding, laser cutting and finishing, through to flatpacks, assembly and installation. It runs a web app at app.cutr.com and a help center at help.cutr.ai; no public developer API or API documentation is published on its site.
image: https://cdn.prod.website-files.com/648c888f1b1e76aef47364f1/6a327c68f07e6ac46ebb7f09_new-logo.svg
layout: provider
modified: '2026-12-15'
name: Cutr
nav: Providers
network: true
overview: 'Cutr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Woodworking, Interior Design, and CNC.


  Cutr''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Cutr Plans Pricing
  plan_count: 1
  slug: cutr-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Cutr Rate Limits
  slug: cutr-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cutr Domain Security
  slug: cutr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cutr
tags:
- Company
- Manufacturing
- Woodworking
- Interior Design
- CNC
- Marketplace
- Construction
website: https://www.cutr.ai/
---
