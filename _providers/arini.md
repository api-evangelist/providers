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
    rate_limit_signal: documented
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
- group: design
  href: https://artifacts.apis.io/arini/lifecycle/arini-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arini-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/arini/hosts/arini-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arini-hosts.yml
- group: other
  href: https://artifacts.apis.io/arini/vendors/arini-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arini-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arini/security/arini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arini-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arini.ai
- group: company
  title: ''
  type: Blog
  url: https://www.arini.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.arini.ai/press
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arini.ai/
- group: start
  title: ''
  type: Login
  url: https://my.arini.ai/
- group: operate
  title: ''
  type: Contact
  url: https://www.arini.ai/book-a-demo
- group: company
  title: ''
  type: About
  url: https://www.arini.ai/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.termsfeed.com/live/f608374e-45e5-4bf0-bdd4-f36af787a0e5
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.termsfeed.com/live/cd828be1-d796-403b-aca0-c03bda634959
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arini-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ariniai/
- group: other
  title: ''
  type: X
  url: https://x.com/usearini
created: '2026-12-09'
description: Arini is a Y Combinator-backed healthcare AI company that builds AI agents for dental practices, Dental Service Organizations (DSOs) and dental groups across the US and Canada. Its AI receptionist answers patient calls 24/7, books and manages appointments, and recovers revenue from missed calls, and Arini positions itself as an AI strategy and deployment partner building agentic infrastructure across enterprise DSO operations, with a call analytics dashboard for customers. No public developer API or documentation is published on its site.
image: https://cdn.prod.website-files.com/6979ee185c5ab85c39c968f9/6a6d8533d6c1be489fffbe55_Arini%20Open%20Graph%20(Social%20Image).png
layout: provider
modified: '2026-12-09'
name: Arini
nav: Providers
network: true
overview: 'Arini is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Artificial Intelligence, and AI Agents.


  Arini''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Arini Plans Pricing
  plan_count: 0
  slug: arini-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Arini Rate Limits
  slug: arini-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 12.1
      score: 8.8
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Arini Domain Security
  slug: arini-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arini
tags:
- Company
- Healthcare
- Dental
- Artificial Intelligence
- AI Agents
- Voice AI
- AI Receptionist
- Appointment Scheduling
website: https://www.arini.ai
---
