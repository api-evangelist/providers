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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/draftaid/hosts/draftaid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/draftaid-hosts.yml
- group: build
  href: https://artifacts.apis.io/draftaid/integrations/draftaid-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/draftaid-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/draftaid/vendors/draftaid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/draftaid-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.draftaid.io/
- group: auth
  href: https://artifacts.apis.io/draftaid/security/draftaid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftaid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://draftaid.io/
- group: company
  title: ''
  type: Blog
  url: https://draftaid.io/blog/
- group: company
  title: ''
  type: About
  url: https://draftaid.io/about/
- group: build
  title: ''
  type: Integrations
  url: https://draftaid.io/integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/draftaid
created: '2026-12-15'
description: Draftaid is a Y Combinator-backed company building AI-powered CAD drawing automation. Its platform converts 3D CAD models into accurate 2D fabrication and manufacturing drawings, automating layout, scaling, break lines, dimensioning and annotation while adapting to a company's own drawing templates and standards, and it integrates with existing CAD tools such as SolidWorks and Inventor. The company serves engineering teams and manufacturers. No public API or developer documentation is advertised on its website.
image: https://draftaid.io/assets/media/5e6dd6ecb1e30d28.webp
layout: provider
modified: '2026-12-15'
name: Draftaid
nav: Providers
network: true
overview: 'Draftaid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CAD, Artificial Intelligence, Engineering, and Manufacturing.


  Draftaid''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Draftaid Plans Pricing
  plan_count: 0
  slug: draftaid-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Draftaid Rate Limits
  slug: draftaid-rate-limits
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Draftaid Domain Security
  slug: draftaid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: draftaid
tags:
- Company
- CAD
- Artificial Intelligence
- Engineering
- Manufacturing
- Drawing Automation
website: https://draftaid.io/
---
