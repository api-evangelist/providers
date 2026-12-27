---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  href: https://artifacts.apis.io/syntheticuserlab-space/plans/syntheticuserlab-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syntheticuserlab-space-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/syntheticuserlab-space/well-known/syntheticuserlab-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syntheticuserlab-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/syntheticuserlab-space/hosts/syntheticuserlab-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syntheticuserlab-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/syntheticuserlab-space/vendors/syntheticuserlab-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syntheticuserlab-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syntheticuserlab-space/security/syntheticuserlab-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntheticuserlab-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syntheticuserlab.space/
- group: commercial
  title: ''
  type: Pricing
  url: https://syntheticuserlab.space/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syntheticuserlab.space/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syntheticuserlab.space/terms/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://syntheticuserlab.space/mcp
  - status: 200
    url: https://syntheticuserlab.space/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: SyntheticUser Lab provides an AI‑powered synthetic user testing platform that lets product teams run usability simulations on Figma prototypes, URLs, or screenshots. By generating AI personas with defined goals, objections, and contexts, the service captures task flows, click paths, heatmaps, and sentiment to surface usability issues, prioritize fixes, and accelerate product decisions. Plans range from indie solo founders to enterprise agencies, offering API access, white‑label reporting, and collaborative workspaces.
image: https://syntheticuserlab.space/assets/syntheticuserlab-console.svg
layout: provider
modified: '2026-11-26'
name: SyntheticUser Lab
nav: Providers
network: true
overview: 'SyntheticUser Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Usability Testing, Synthetic Users, Software-as-a-Service, and Product Management.


  SyntheticUser Lab''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: SyntheticUser Lab Plans Pricing
  plan_count: 3
  slug: syntheticuserlab-space-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SyntheticUser Lab Domain Security
  slug: syntheticuserlab-space-domain-security
  summary_line: TLSv1.3 · HSTS
slug: syntheticuserlab-space
tags:
- Artificial Intelligence
- Usability Testing
- Synthetic Users
- Software-as-a-Service
- Product Management
website: https://syntheticuserlab.space/
---
