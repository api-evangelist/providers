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
api_count: 1
apis:
- description: ProjectLocker provides Subversion and Git repository hosting APIs, documented in the Help portal.
  name: ProjectLocker API
  slug: projectlocker-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/projectlocker/plans/projectlocker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/projectlocker-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/projectlocker/authentication/projectlocker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/projectlocker-authentication.yml
- group: agent
  href: https://artifacts.apis.io/projectlocker/well-known/projectlocker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/projectlocker-well-known.yml
- group: other
  href: https://artifacts.apis.io/projectlocker/hosts/projectlocker-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/projectlocker-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: http://projectlocker.com/terms
- group: operate
  title: ''
  type: Support
  url: http://help.projectlocker.com
- group: start
  title: ''
  type: SignUp
  url: https://signup.projectlocker.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.projectlocker.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://projectlocker.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.projectlocker.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.projectlocker.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.projectlocker.com/help/how-can-i-setup-tortoisegit-on-windows
- group: docs
  title: ''
  type: Documentation
  url: https://help.projectlocker.com/
- group: auth
  href: https://artifacts.apis.io/projectlocker/security/projectlocker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectlocker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.projectlocker.com
coverage:
  checked: '2026-12-20'
  detail: Help portal provides documentation but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://help.projectlocker.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: ProjectLocker provides secure, enterprise‑grade Subversion and Git repository hosting along with integrated project management tools such as Trac, issue tracking, wikis, and continuous integration. Founded in 2003, the service offers tiered plans for teams of all sizes, features IP‑based access restrictions, automated backups, and 24/7 monitoring. It serves developers in over 100 countries, emphasizing data privacy, encrypted connections, and compliance with standards like SSAE‑16. The platform also integrates with popular tools like Basecamp, HipChat, and FogBugz, and offers a help portal, blog, and extensive documentation for developers.
layout: provider
modified: '2026-12-20'
name: Projectlocker
nav: Providers
network: true
overview: 'Projectlocker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Hosting, Subversion, Version Control, and Project Management.


  Projectlocker''s developer surface includes authentication, support, signup flow, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Projectlocker Plans Pricing
  plan_count: 4
  slug: projectlocker-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 27.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 53.6
    operational_transparency: 9.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Projectlocker Authentication
  slug: projectlocker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Projectlocker Domain Security
  slug: projectlocker-domain-security
  summary_line: TLSv1.3
slug: projectlocker
tags:
- Company
- Code Hosting
- Subversion
- Version Control
- Project Management
- CI/CD
website: https://www.projectlocker.com
---
