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
  href: https://artifacts.apis.io/peculiar-systems/plans/peculiar-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peculiar-systems-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/peculiar-systems/llms/peculiar-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peculiar-systems-llms.txt
- group: other
  href: https://artifacts.apis.io/peculiar-systems/hosts/peculiar-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peculiar-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/peculiar-systems/vendors/peculiar-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peculiar-systems-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.peculiar.systems/
- group: auth
  href: https://artifacts.apis.io/peculiar-systems/security/peculiar-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peculiar-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peculiar.systems/
- group: docs
  title: ''
  type: Documentation
  url: https://peculiar.systems/about
- group: commercial
  title: ''
  type: Pricing
  url: https://peculiar.systems/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peculiar.systems/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peculiar.systems/privacy
- group: company
  title: ''
  type: Blog
  url: https://peculiar.systems/notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peculiar-systems
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI spec found at known endpoints (all returned 404 or no response).
  evidence:
  - status: 0
    url: https://api.peculiar.systems/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-20'
description: Peculiar Systems is an independent software studio based in Tbilisi, Georgia, founded in 2026. It builds small, sharp products that address niche compliance, data, and developer‑tool problems often overlooked by larger software. Its offerings include open‑data feeds, compliance checks, invoicing tools, and developer‑focused APIs, all published with open licenses and transparent data sources.
image: https://peculiar.systems/og.png
layout: provider
modified: '2026-11-20'
name: Peculiar Systems
nav: Providers
network: true
overview: 'Peculiar Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Studio, Compliance, and Data.


  Peculiar Systems'' developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Peculiar Systems Plans Pricing
  plan_count: 3
  slug: peculiar-systems-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peculiar Systems Domain Security
  slug: peculiar-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peculiar-systems
tags:
- Software
- Studio
- Compliance
- Data
website: https://peculiar.systems/
---
