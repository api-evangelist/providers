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
- group: design
  href: https://artifacts.apis.io/emi-labs/conformance/emi-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emi-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/emi-labs/hosts/emi-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emi-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/emi-labs/integrations/emi-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/emi-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emi-labs/vendors/emi-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emi-labs-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.emilabs.ai/
- group: auth
  href: https://artifacts.apis.io/emi-labs/security/emi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emi-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emilabs.ai
- group: company
  title: ''
  type: Blog
  url: https://www.emilabs.ai/en/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.emilabs.ai/en/integrations
- group: auth
  title: ''
  type: Security
  url: https://www.emilabs.ai/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emilabs.ai/en/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.emilabs.ai/en/about
- group: operate
  title: ''
  type: Support
  url: https://help.emilabs.ai/en-US/emilabs
- group: start
  title: ''
  type: Login
  url: https://app.emilabs.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emilabs
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@emilabs
created: '2026-12-15'
description: 'Emi Labs (brand: Emi) builds AI agents that help large employers hire and retain frontline, hourly workers, attracting, screening, scheduling interviews, hiring and supporting retention over conversational channels. Backed by Y Combinator, it serves retail, restaurant and consumer brands mainly in Mexico and Latin America (customer stories include Heineken, OXXO, Pizza Hut and The Home Depot Mexico). Its public site lists integrations and a security page; no public developer API documentation was found.'
image: https://www.emilabs.ai/images/og-default.jpg
layout: provider
modified: '2026-12-15'
name: Emi Labs
nav: Providers
network: true
overview: 'Emi Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Human Resources, Artificial Intelligence, and AI Agents.


  Emi Labs'' developer surface includes documentation, engineering blog, support, YouTube channel, and 12 more developer resources.'
plans:
- name: Emi Labs Plans Pricing
  plan_count: 0
  slug: emi-labs-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Emi Labs Rate Limits
  slug: emi-labs-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 18.8
      score: 16.8
      weight: 0.15
    base: 15.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emi Labs Domain Security
  slug: emi-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emi-labs
tags:
- Company
- Recruiting
- Human Resources
- Artificial Intelligence
- AI Agents
- Frontline Workforce
- Hiring
- Latin America
website: https://www.emilabs.ai
---
