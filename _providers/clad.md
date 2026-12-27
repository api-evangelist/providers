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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/clad/plans/clad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clad/changelog/clad-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clad-changelog.yml
- group: agent
  href: https://artifacts.apis.io/clad/llms/clad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clad-llms.txt
- group: agent
  href: https://artifacts.apis.io/clad/well-known/clad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clad-well-known.yml
- group: other
  href: https://artifacts.apis.io/clad/hosts/clad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clad-hosts.yml
- group: other
  href: https://artifacts.apis.io/clad/vendors/clad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clad-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withclad
- group: auth
  href: https://artifacts.apis.io/clad/security/clad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withclad.com/
- group: company
  title: ''
  type: Blog
  url: https://www.withclad.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.withclad.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.withclad.com/locates/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withclad.com/locates/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withclad.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withclad.com/legal/terms
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec was found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.withclad.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Clad provides an AI‑native platform for billing and project management tailored to utility construction. It enables tracking of field production, accurate billing, and automation of operations for contractors and utilities. The service offers features such as real‑time project dashboards, integration with accounting systems, and AI‑driven insights to improve efficiency and reduce errors in large‑scale construction projects.
image: https://www.withclad.com/og/clad-og.png?v=2
layout: provider
modified: '2026-12-14'
name: Clad
nav: Providers
network: true
overview: 'Clad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction Software, Utility Billing, Field Data Capture, 811 Locates, and Vendor Management.


  Clad''s developer surface includes changelog, engineering blog, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: Clad Plans Pricing
  plan_count: 3
  slug: clad-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 21.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.52
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clad Domain Security
  slug: clad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clad
tags:
- Construction Software
- Utility Billing
- Field Data Capture
- 811 Locates
- Vendor Management
- Project Management
website: https://www.withclad.com/
---
