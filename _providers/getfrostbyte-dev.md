---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getfrostbyte-dev/plans/getfrostbyte-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfrostbyte-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getfrostbyte-dev/changelog/getfrostbyte-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getfrostbyte-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getfrostbyte-dev/authentication/getfrostbyte-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getfrostbyte-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/getfrostbyte-dev/llms/getfrostbyte-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfrostbyte-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/getfrostbyte-dev/well-known/getfrostbyte-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfrostbyte-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfrostbyte-dev/hosts/getfrostbyte-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfrostbyte-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfrostbyte-dev/vendors/getfrostbyte-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfrostbyte-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getfrostbyte.dev/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://getfrostbyte.dev/contact/support
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.getfrostbyte.dev/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfrostbyte.dev/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://getfrostbyte.dev/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://getfrostbyte.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://getfrostbyte.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/getfrostbyte-dev/security/getfrostbyte-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfrostbyte-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfrostbyte.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://getfrostbyte.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://getfrostbyte.dev/pricing
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getfrostbyte.dev/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered HTML with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://getfrostbyte.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Frostbyte provides a product workspace for software teams and agents, enabling feedback, tasks, releases, and agent context in one place. Founded by Thomas Hamilton‑Smith under Sky Enterprises, it aims to streamline development workflows and improve collaboration across teams.
image: https://getfrostbyte.dev/images/marketing/Promo-New.jpg
layout: provider
modified: '2026-11-09'
name: Frostbyte
nav: Providers
network: true
overview: 'Frostbyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Collaboration, Project Management, Workspace, and Agents.


  Frostbyte''s developer surface includes changelog, authentication, support, getting-started guide, documentation, pricing, and 13 more developer resources.'
plans:
- name: Frostbyte Plans Pricing
  plan_count: 4
  slug: getfrostbyte-dev-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getfrostbyte-dev/getfrostbyte-dev-2026-12-08T212054.png
security:
- kind: authentication
  name: Frostbyte Authentication
  slug: getfrostbyte-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Frostbyte Domain Security
  slug: getfrostbyte-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getfrostbyte-dev
tags:
- Software
- Collaboration
- Project Management
- Workspace
- Agents
website: https://getfrostbyte.dev/
---
