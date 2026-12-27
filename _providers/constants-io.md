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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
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
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Constants provides a platform for creating user digital twins to simulate and analyze product decisions.
  name: Constants API
  slug: constants-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/constants-io/vendors/constants-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/constants-io-vendors.yml
- group: agent
  href: https://artifacts.apis.io/constants-io/llms/constants-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/constants-io-llms.txt
- group: other
  href: https://artifacts.apis.io/constants-io/a2a/constants-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/constants-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/constants-io/well-known/constants-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/constants-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/constants-io/hosts/constants-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/constants-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.constants.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.constants.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.constants.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.constants.io/
- group: auth
  href: https://artifacts.apis.io/constants-io/security/constants-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constants-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.constants.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.constants.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.constants.io/.well-known/skills/index.json
coverage:
  checked: '2026-11-04'
  detail: Documentation pages are served as markdown but require rendering to discover contracts, none were found.
  evidence:
  - status: 200
    url: https://docs.constants.io/introduction.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-04'
description: Constants provides a platform for creating user digital twins to simulate and analyze product decisions. Their service lets teams run quick simulations of user behavior on websites or apps, generating reports on conversion, hesitation points, and actionable insights within about 20 minutes. The platform includes features like test files, reports, credit‑based simulation usage, and integrations with Discord, Google, and email for authentication. It aims to help product teams make data‑driven decisions efficiently.
image: https://www.constants.io/_testing/og-image.png?v=20261002
layout: provider
modified: '2026-11-04'
name: Constants
nav: Providers
network: true
overview: 'Constants is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Twin, Simulation, Product Analytics, and User Behavior.


  Constants'' developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Constants Domain Security
  slug: constants-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: constants-io
tags:
- Company
- Digital Twin
- Simulation
- Product Analytics
- User Behavior
website: https://www.constants.io/
---
