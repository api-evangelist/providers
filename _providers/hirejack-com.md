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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hirejack-com/plans/hirejack-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirejack-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hirejack-com/well-known/hirejack-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirejack-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirejack-com/hosts/hirejack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirejack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirejack-com/vendors/hirejack-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirejack-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://hirejack.com/companies/vanta.com/
- group: auth
  title: ''
  type: Security
  url: https://hirejack.com/jobs/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirejack.com/industries/privacy-compliance/
- group: commercial
  title: ''
  type: Pricing
  url: https://hirejack.com/pricing.html
- group: company
  title: ''
  type: Newsroom
  url: https://hirejack.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://hirejack.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://hirejack.com/blog/
- group: auth
  href: https://artifacts.apis.io/hirejack-com/security/hirejack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirejack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirejack.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://hirejack.com/mcp
  - status: 200
    url: https://hirejack.com/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: HireJack provides tech job market intelligence, aggregating over 150,000 live tech postings from 380 company career pages. Each posting is parsed into skills, salary ranges, visa policy, and seniority, enabling AI assistants to match candidates to roles and track hiring trends across the industry.
image: https://hirejack.com/og/home.png
layout: provider
modified: '2026-11-11'
name: HireJack
nav: Providers
network: true
overview: 'HireJack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Market Intelligence, Tech Jobs, Salary Data, Hiring Trends, and Company Profiles.


  HireJack''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: HireJack Plans Pricing
  plan_count: 6
  slug: hirejack-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 9.5
  previous_composite: 17.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HireJack Domain Security
  slug: hirejack-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hirejack-com
tags:
- Job Market Intelligence
- Tech Jobs
- Salary Data
- Hiring Trends
- Company Profiles
website: https://hirejack.com/
---
