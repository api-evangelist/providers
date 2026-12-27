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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/corinex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/corinex/hosts/corinex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corinex-hosts.yml
- group: other
  href: https://artifacts.apis.io/corinex/vendors/corinex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corinex-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.corinex.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corinex.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.corinex.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.corinex.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Corinex
- group: auth
  href: https://artifacts.apis.io/corinex/security/corinex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corinex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corinex.com/
- group: other
  href: https://artifacts.apis.io/corinex/privacy/corinex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corinex-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.corinex.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Corinex provides broadband‑over‑power‑lines (BPL) based grid visibility and flexibility solutions. Its offerings target energy companies such as electric utilities, EV manufacturers, and EV charging providers, helping them automate electricity infrastructure and integrate low‑carbon technologies.
image: https://cdn.prod.website-files.com/62337650701b6f122d6b4d65/65974a1b88b276d54f09900f_corinex-broadband-over-power-line-homepage.webp
layout: provider
modified: '2026-10-21'
name: Corinex
nav: Providers
network: true
overview: Corinex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Broadband over Power Lines, Grid Visibility, Grid Flexibility, Smart Grid, and Energy Utilities.
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.2
      score: 9.7
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corinex/corinex-2026-11-03T125335.png
security:
- kind: domain-security
  name: Corinex Domain Security
  slug: corinex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corinex
tags:
- Broadband over Power Lines
- Grid Visibility
- Grid Flexibility
- Smart Grid
- Energy Utilities
- Distributed Energy Resources
- Renewable Integration
website: https://www.corinex.com/
---
