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
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/everfi/changelog/everfi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/everfi-changelog.yml
- group: other
  href: https://artifacts.apis.io/everfi/hosts/everfi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everfi-hosts.yml
- group: other
  href: https://artifacts.apis.io/everfi/vendors/everfi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everfi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.everfi.com/
- group: company
  title: ''
  type: Newsroom
  url: https://everfi.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.everfi.com/getting-started?hsLang=en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/everfi/security/everfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everfi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://everfi.com/support/
- group: company
  title: ''
  type: Blog
  url: https://everfi.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everfi.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everfi.com/terms-of-service/
- group: other
  title: ''
  type: Leadership
  url: https://everfi.com/about/leadership-team/
coverage:
  checked: '2026-12-01'
  detail: The developer portal pages are JavaScript-rendered and no machine‑readable OpenAPI or other contract could be discovered.
  evidence:
  - status: 404
    url: https://everfi.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: EverFi provides digital learning solutions focused on financial literacy, health, and workforce readiness for K‑12 schools, higher education, and corporate partners. Their platform offers interactive courses, assessments, and analytics to help learners build essential life skills. EverFi serves educators, students, and organizations worldwide, delivering curriculum‑aligned content across topics such as economics, health, substance‑abuse prevention, and career development.
layout: provider
modified: '2026-12-01'
name: EverFi
nav: Providers
network: true
overview: 'EverFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Financial Literacy, Health, Workforce Readiness, and K-12.


  EverFi''s developer surface includes changelog, support, getting-started guide, documentation, engineering blog, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EverFi Domain Security
  slug: everfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everfi
tags:
- Education
- Financial Literacy
- Health
- Workforce Readiness
- K-12
website: https://everfi.com/
---
