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
  href: https://artifacts.apis.io/statey-ai/plans/statey-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statey-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statey-ai/conformance/statey-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statey-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/statey-ai/hosts/statey-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statey-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/statey-ai/vendors/statey-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statey-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/statey-ai/security/statey-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statey-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statey.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.statey.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.statey.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statey.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statey.ai/terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.statey.ai
coverage:
  checked: '2026-11-25'
  detail: Documentation at https://www.statey.ai/docs provides API information but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files were found.
  evidence:
  - status: 200
    url: https://www.statey.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Statey provides a hosted, agent‑driven database that lets AI agents store, query, and manage structured records with full versioning, attribution, and relational links. It eliminates the need for separate spreadsheets or custom back‑ends, offering a single source of truth for AI‑powered workflows, complete with a web console, API, and integrations for popular agents like Claude and ChatGPT.
image: https://www.statey.ai/og.png
layout: provider
modified: '2026-11-25'
name: Statey
nav: Providers
network: true
overview: 'Statey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Database, Agents, State Management, and Software-as-a-Service.


  Statey''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Statey Plans Pricing
  plan_count: 4
  slug: statey-ai-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 20.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Statey Domain Security
  slug: statey-ai-domain-security
  summary_line: TLSv1.3
slug: statey-ai
tags:
- Artificial Intelligence
- Database
- Agents
- State Management
- Software-as-a-Service
website: https://statey.ai/
---
