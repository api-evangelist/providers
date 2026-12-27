---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.matidor.com/
- group: commercial
  href: https://artifacts.apis.io/matidorcom/plans/matidorcom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matidorcom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/matidorcom/changelog/matidorcom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/matidorcom-changelog.yml
- group: auth
  href: https://artifacts.apis.io/matidorcom/authentication/matidorcom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matidorcom-authentication.yml
- group: agent
  href: https://artifacts.apis.io/matidorcom/llms/matidorcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matidorcom-llms.txt
- group: other
  href: https://artifacts.apis.io/matidorcom/hosts/matidorcom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matidorcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/matidorcom/vendors/matidorcom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matidorcom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://matidor.com/resources/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.matidor.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://matidor.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://matidor.com/help-topics/whats-new
- group: company
  title: ''
  type: Blog
  url: https://matidor.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://matidor.com/video-categories/getting-started
- group: auth
  href: https://artifacts.apis.io/matidorcom/security/matidorcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matidorcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matidor.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.matidor.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matidor.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matidor.com/terms-of-use
coverage:
  checked: '2026-12-21'
  detail: Provider documentation at https://app.matidor.com returns HTML pages but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.matidor.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Matidor provides GIS-native field operations software that enables environmental and energy teams to track projects, budgets, field updates, and compliance workflows on a live map. Their platform offers location intelligence, project management, and cost control tools tailored for industries such as oil and gas, environmental services, field biology, and vegetation management. By consolidating data into a single interactive map, Matidor helps teams catch delays early, improve decision‑making, and maintain regulatory compliance across field operations.
image: https://cdn.prod.website-files.com/695eb43c9e46e974eca7101b/69a3189597944292eab3d135_OG.png
layout: provider
modified: '2026-12-21'
name: Matidor
nav: Providers
network: true
overview: 'Matidor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Field Operations, Project Management, Budget Control, Environmental Services, and Oil and Gas.


  Matidor''s developer surface includes documentation, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 11 more developer resources.'
plans:
- name: Matidor Plans Pricing
  plan_count: 3
  slug: matidorcom-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.2
      score: 15.6
      weight: 0.15
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 28.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Matidor Authentication
  slug: matidorcom-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Matidor Domain Security
  slug: matidorcom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: matidorcom
tags:
- Field Operations
- Project Management
- Budget Control
- Environmental Services
- Oil and Gas
- Vegetation Management
- Location Intelligence
website: https://matidor.com/
---
