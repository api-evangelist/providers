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
  href: https://artifacts.apis.io/evardi/hosts/evardi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evardi-hosts.yml
- group: other
  href: https://artifacts.apis.io/evardi/vendors/evardi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evardi-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://evardi.ai/
- group: auth
  href: https://artifacts.apis.io/evardi/security/evardi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evardi-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evardi.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evardi.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://evardi.ai/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evardi-energy/
created: '2026-12-15'
description: Evardi (Evardi Inc., YC F26) builds AI agents for electric distribution utilities that aim to cut outage minutes. It models a utility's grid from the transmission line down to each meter, including load and distributed energy resources at the grid edge, provides virtual meters for transformers without new hardware, plans switching orders and storm restoration changes before they happen, and leaves the final call to the utility's engineers in the control room. No public API or developer documentation is published.
image: https://evardi.ai/opengraph-image.png?opengraph-image.0hyczduh0y2wr.png
layout: provider
modified: '2026-12-16'
name: Evardi
nav: Providers
network: true
overview: Evardi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Utilities, Power Grid, and Outage Management.
plans:
- name: Evardi Plans Pricing
  plan_count: 0
  slug: evardi-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Evardi Rate Limits
  slug: evardi-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 13.2
      score: 13.6
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evardi Domain Security
  slug: evardi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evardi
tags:
- Company
- Energy
- Electric Utilities
- Power Grid
- Outage Management
- Artificial Intelligence
- AI Agents
website: https://evardi.ai/
---
