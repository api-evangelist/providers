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
  href: https://artifacts.apis.io/happify-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/happify-health/hosts/happify-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happify-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/happify-health/vendors/happify-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happify-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twill.health/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twill.health/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.twill.health/news
- group: company
  title: ''
  type: Blog
  url: https://blog.twill.health/the-loop
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/happify-health/security/happify-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happify-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.twill.health/
coverage:
  checked: '2026-12-03'
  detail: Provider's website offers no machine‑readable API specification despite public documentation pages.
  evidence:
  - status: 200
    url: https://www.twill.health/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Twill provides a unified digital care platform that delivers mental health, pregnancy, and chronic condition support. It partners with employers, health plans, and pharmaceutical companies to improve health outcomes and deliver measurable value. The platform is available in multiple languages and serves over 18 million people.
layout: provider
modified: '2026-12-03'
name: Twill
nav: Providers
network: true
overview: 'Twill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Health, Health Plans, Pharma, Mental Health, and Pregnancy.


  Twill''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/happify-health/happify-health-2026-12-08T213907.png
security:
- kind: domain-security
  name: Twill Domain Security
  slug: happify-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: happify-health
tags:
- Digital Health
- Health Plans
- Pharma
- Mental Health
- Pregnancy
- Application
website: https://www.twill.health/
---
