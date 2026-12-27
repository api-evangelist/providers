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
api_count: 1
apis:
- description: MTDT provides a Salesforce DevOps platform with deployment, backup, and metadata management APIs. Documentation is at https://docs.mtdt.io/.
  name: MTDT API
  slug: mtdt-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mtdt-io/plans/mtdt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mtdt-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mtdt.io/security
- group: agent
  href: https://artifacts.apis.io/mtdt-io/llms/mtdt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mtdt-io-llms.txt
- group: other
  href: https://artifacts.apis.io/mtdt-io/hosts/mtdt-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mtdt-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mtdt-io/vendors/mtdt-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mtdt-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mtdt.io/security
- group: auth
  href: https://artifacts.apis.io/mtdt-io/security/mtdt-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mtdt-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mtdt-io/security/mtdt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtdt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mtdt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mtdt.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://mtdt.io/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@mtdt.io
created: '2026-11-18'
description: mtdt is a Salesforce DevOps platform offering all‑in‑one tools for easy deployments, backups, migrations, and AI‑assisted development. It enables teams to compare orgs visually, edit before deployment, generate test data, sync Git, and automate CI/CD for Salesforce environments, enhancing productivity and reliability across agencies and enterprises.
image: https://static.tildacdn.net/tild3430-3131-4237-b339-396264313339/Website_badge.svg
layout: provider
modified: '2026-11-18'
name: mtdt
nav: Providers
network: true
overview: 'mtdt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Salesforce DevOps, Deployment, Backups, Migrations, and Metadata Management.


  mtdt''s developer surface includes documentation, pricing, support, and 9 more developer resources.'
plans:
- name: mtdt Plans Pricing
  plan_count: 3
  slug: mtdt-io-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mtdt Domain Security
  slug: mtdt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: mtdt Trust Center
  slug: mtdt-io-trust-center
  summary_line: ISO 27001, GDPR
slug: mtdt-io
tags:
- Salesforce DevOps
- Deployment
- Backups
- Migrations
- Metadata Management
- Version Control
- Code Analysis
- Release Management
website: https://mtdt.io/
---
