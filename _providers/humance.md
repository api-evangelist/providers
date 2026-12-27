---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  href: https://artifacts.apis.io/humance/plans/humance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humance-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/humance/hosts/humance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humance-hosts.yml
- group: other
  href: https://artifacts.apis.io/humance/vendors/humance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/humance/security/humance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humance.tech/
- group: company
  title: ''
  type: Blog
  url: https://www.humance.tech/blog.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humance.tech/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humance.tech/data-and-privacy-policy.html
created: '2026-12-16'
description: Humance builds AI agents for construction teams that turn document chaos into construction clarity. Trained on construction documents such as drawings, specifications, submittals, RFIs, change orders and project emails, the Humance agent makes a source-grounded first pass through project paperwork, flags potential conflicts and prepares the next action while the team stays in control of review and decisions. Humance is a Y Combinator company (Winter 2021) based in Seoul, South Korea. No public API or developer documentation was found on its site.
image: https://www.humance.tech/favicon_io/apple-touch-icon.png
layout: provider
modified: '2026-12-16'
name: Humance
nav: Providers
network: true
overview: 'Humance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Construction, and Construction Technology.


  Humance''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Humance Plans Pricing
  plan_count: 1
  slug: humance-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Humance Rate Limits
  slug: humance-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Humance Domain Security
  slug: humance-domain-security
  summary_line: TLSv1.3 · HSTS
slug: humance
tags:
- Company
- Artificial Intelligence
- AI Agents
- Construction
- Construction Technology
- Document Management
- Y Combinator
website: https://www.humance.tech/
---
