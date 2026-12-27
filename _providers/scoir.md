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
  href: https://artifacts.apis.io/scoir/plans/scoir-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scoir-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/scoir/llms/scoir-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scoir-llms.txt
- group: auth
  href: https://artifacts.apis.io/scoir/well-known/scoir-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scoir-community-security.txt
- group: agent
  href: https://artifacts.apis.io/scoir/well-known/scoir-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scoir-well-known.yml
- group: other
  href: https://artifacts.apis.io/scoir/hosts/scoir-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scoir-hosts.yml
- group: other
  href: https://artifacts.apis.io/scoir/vendors/scoir-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scoir-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scoir.com/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scoir.com/cbos/pricing
- group: start
  title: ''
  type: Login
  url: https://community.scoir.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.scoir.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.scoir.com/colleges/apply-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.scoir.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scoir
- group: auth
  href: https://artifacts.apis.io/scoir/security/scoir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scoir.com:443/
coverage:
  checked: '2026-12-21'
  detail: Developer portal pages render via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 404
    url: https://www.scoir.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: Scoir provides a cloud‑based college admissions platform that connects students, families, and high schools with colleges and universities. The Scoir network helps users explore college options, manage applications, and access resources such as webinars, podcasts, and personalized guidance. By integrating with school counseling tools and offering analytics for districts, Scoir aims to simplify the college‑search journey and improve enrollment outcomes across the United States.
layout: provider
modified: '2026-12-21'
name: Scoir
nav: Providers
network: true
overview: 'Scoir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, College Admissions, Software-as-a-Service, Student Services, and Education Technology.


  Scoir''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Scoir Plans Pricing
  plan_count: 3
  slug: scoir-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 23.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scoir Domain Security
  slug: scoir-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scoir
tags:
- Education
- College Admissions
- Software-as-a-Service
- Student Services
- Education Technology
website: https://www.scoir.com:443/
---
