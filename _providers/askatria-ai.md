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
  href: https://artifacts.apis.io/askatria-ai/plans/askatria-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askatria-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/askatria-ai/llms/askatria-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askatria-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/askatria-ai/well-known/askatria-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askatria-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/askatria-ai/hosts/askatria-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askatria-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/askatria-ai/vendors/askatria-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askatria-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askatria.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askatria.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://askatria.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://askatria.ai/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://askatria.ai/dashboard/scout/agents/reference
- group: auth
  href: https://artifacts.apis.io/askatria-ai/security/askatria-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askatria-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askatria.ai/
- group: commercial
  href: https://artifacts.apis.io/askatria-ai/terms/askatria-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askatria-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askatria-ai/privacy/askatria-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askatria-ai-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: API reference page at https://askatria.ai/api returns HTML rendered by JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://askatria.ai/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Atria provides site intelligence for teams and AI, offering AI‑driven analysis of land acquisition, zoning, permitting, and feasibility studies across the United States. Their platform scores sites, aggregates parcel data, and enables agents to query the Atria MCP server for detailed insights, supporting developers, consultants, and government agencies in making data‑informed decisions.
image: https://askatria.ai/og-card.png
layout: provider
modified: '2026-11-01'
name: Atria
nav: Providers
network: true
overview: 'Atria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Land-Intelligence, Site Selection, and Zoning.


  Atria''s developer surface includes pricing, API reference, and 12 more developer resources.'
plans:
- name: Atria Plans Pricing
  plan_count: 4
  slug: askatria-ai-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askatria-ai/askatria-ai-2026-12-08T192944.png
security:
- kind: domain-security
  name: Atria Domain Security
  slug: askatria-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: askatria-ai
tags:
- Company
- Artificial Intelligence
- Land-Intelligence
- Site Selection
- Zoning
website: https://askatria.ai/
---
