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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LeadProof provides a machine-readable API via MCP tools endpoint.
  name: LeadProof API
  slug: leadproof-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/leadproof-co/plans/leadproof-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadproof-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/leadproof-co/llms/leadproof-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadproof-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadproof-co/well-known/leadproof-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadproof-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadproof-co/hosts/leadproof-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadproof-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadproof-co/vendors/leadproof-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadproof-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadproof.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadproof.co/privacy
- group: company
  title: ''
  type: Blog
  url: https://leadproof.co/blog/
- group: auth
  href: https://artifacts.apis.io/leadproof-co/security/leadproof-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadproof-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadproof.co/
- group: docs
  title: ''
  type: Documentation
  url: https://leadproof.co/#pricing
coverage:
  checked: '2026-11-15'
  detail: Provider only offers MCP tools endpoint without a published OpenAPI spec.
  evidence:
  - status: 302
    url: https://leadproof.co/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeadProof provides fresh B2B leads sourced directly from Google Maps at order time, delivering verified email addresses, review-quality filtering, and CRM deduplication. Customers pay per delivered lead, with pricing starting at $0.07 per lead. The service emphasizes real-time data, verification, and scalable pricing tiers for businesses of all sizes.
layout: provider
modified: '2026-11-15'
name: LeadProof
nav: Providers
network: true
overview: 'LeadProof is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Leads, Verification, and CRM.


  LeadProof''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: LeadProof Plans Pricing
  plan_count: 3
  slug: leadproof-co-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 14.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LeadProof Domain Security
  slug: leadproof-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leadproof-co
tags:
- Company
- B2B
- Leads
- Verification
- CRM
website: https://leadproof.co/
---
