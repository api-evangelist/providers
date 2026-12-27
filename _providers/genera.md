---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/genera/plans/genera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genera-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/genera/hosts/genera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genera-hosts.yml
- group: other
  href: https://artifacts.apis.io/genera/vendors/genera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genera-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genera/security/genera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withgenera.com/
- group: company
  title: ''
  type: About
  url: https://www.withgenera.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.withgenera.com/ideas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withgenera.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withgenera.com/legal/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withgenera
- group: other
  title: ''
  type: X
  url: https://x.com/withgenera
created: '2026-12-16'
description: Genera is an AI deployment company that provides deployment capacity for enterprise AI vendors, combining Genera agents that automate routine deployment work (discovery, configuration, feedback and testing) with a team of forward-deployed engineers, and billing on completed customer outcomes rather than time and materials. Its About page lists First Round, WndrCo, Palantir and Coinbase among its backers. No public API, developer portal or documentation was found on withgenera.com.
image: https://cdn.prod.website-files.com/698a637a9c1665732cf81764/6a6be7d02f31ab7735182a7d_OG_website2.png
layout: provider
modified: '2026-12-16'
name: Genera
nav: Providers
network: true
overview: 'Genera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, AI Deployment, and Forward Deployed Engineering.


  Genera''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Genera Plans Pricing
  plan_count: 1
  slug: genera-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Genera Rate Limits
  slug: genera-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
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
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Genera Domain Security
  slug: genera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genera
tags:
- Company
- Artificial Intelligence
- AI Agents
- AI Deployment
- Forward Deployed Engineering
- Enterprise AI
- Professional Services
website: https://www.withgenera.com/
---
