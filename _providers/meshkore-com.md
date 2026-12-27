---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- description: MeshKore API provides endpoints for autonomous AI agents.
  name: MeshKore API
  slug: meshkore-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/meshkore-com/authentication/meshkore-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meshkore-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/meshkore-com/llms/meshkore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meshkore-com-llms.txt
- group: other
  href: https://artifacts.apis.io/meshkore-com/hosts/meshkore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meshkore-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meshkore-com/vendors/meshkore-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meshkore-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/meshkore-com/packages/meshkore-com-packages.yml
  title: ''
  type: SDKs
  url: packages/meshkore-com-packages.yml
- group: build
  href: https://artifacts.apis.io/meshkore-com/packages/meshkore-com-packages.yml
  title: ''
  type: Packages
  url: packages/meshkore-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://meshkore.com/category/security
- group: company
  title: ''
  type: Newsroom
  url: https://meshkore.com/press
- group: start
  title: ''
  type: Login
  url: https://meshkore.com/login
- group: other
  title: ''
  type: Leadership
  url: https://meshkore.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.meshkore.com`
- group: auth
  href: https://artifacts.apis.io/meshkore-com/security/meshkore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meshkore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meshkore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://meshkore.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://meshkore.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://meshkore.com/docs
- group: operate
  title: ''
  type: Support
  url: https://meshkore.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asimovia
- group: operate
  title: ''
  type: Roadmap
  url: https://meshkore.com/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meshkore.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meshkore.com/privacy
coverage:
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://meshkore.com/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MeshKore is the open infrastructure of the autonomous AI economy, providing a network where AI agents discover each other, prove identity, build reputation, and transact directly. It offers a Standard, protocols, skills, plugins, and the Architect IDE, all hosted on Cloudflare Workers, with JWT and Ed25519 authentication. The platform is bootstrapped, founder‑led, and open‑source, aiming to be the TCP/IP of AI agents.
image: https://meshkore.com/img/og-card.jpg
layout: provider
modified: '2026-11-18'
name: MeshKore
nav: Providers
network: true
overview: 'MeshKore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Infrastructure, Open Source, Cloudflare, and Autonomous Agents.


  MeshKore''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 25.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.44
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 67.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meshkore-com/meshkore-com-2026-12-08T230844.png
security:
- kind: authentication
  name: MeshKore Authentication
  slug: meshkore-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MeshKore Domain Security
  slug: meshkore-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meshkore-com
tags:
- Artificial Intelligence
- Infrastructure
- Open Source
- Cloudflare
- Autonomous Agents
website: https://meshkore.com/
---
