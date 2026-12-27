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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Lumin monitoring platform, providing endpoints for agents, metrics, alerts, and plans.
  name: Lumin API
  slug: lumin-api
- baseURL: https://api.getlumin.dev
  baseurl_source: declared
  description: 'Lumin API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Lumin API
  slug: getlumin-dev-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/getlumin-dev/capabilities/getlumin-dev-capability-edges.yml
  title: Lumin Business Capability Map
  type: CapabilityMap
  url: capabilities/getlumin-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getlumin-dev/plans/getlumin-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getlumin-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getlumin-dev/rules/getlumin-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/getlumin-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/getlumin-dev/vocabulary/getlumin-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlumin-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getlumin-dev/conformance/getlumin-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlumin-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlumin-dev/well-known/getlumin-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getlumin-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getlumin-dev/hosts/getlumin-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlumin-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getlumin-dev/vendors/getlumin-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getlumin-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlumin.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlumin.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.getlumin.dev/plans/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getlumin.dev/quickstart/
- group: auth
  href: https://artifacts.apis.io/getlumin-dev/security/getlumin-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlumin-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlumin.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getlumin.dev/
- group: company
  title: ''
  type: Blog
  url: https://getlumin.dev/blog/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getlumin.dev/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are served as JavaScript‑rendered HTML, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.getlumin.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Lumin provides Docker Compose monitoring for small teams, offering uptime checks, logs, metrics, and Slack alerts without requiring an SDK. Users can get live monitoring in 10 minutes, with a simple agent installation and optional integration into their applications. The platform includes a web dashboard, pricing tiers from free hobby to studio plans, and supports quick setup via a Docker Compose file.
image: https://getlumin.dev/og.png
layout: provider
modified: '2026-11-09'
name: Lumin
nav: Providers
network: true
overview: 'Lumin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Docker, DevOps, Software-as-a-Service, and Small Teams.


  The Lumin catalog on APIs.io includes 1 Spectral governance ruleset.


  Lumin''s developer surface includes pricing, getting-started guide, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Lumin Plans Pricing
  plan_count: 4
  slug: getlumin-dev-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Lumin API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: getlumin-dev-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 29.5
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getlumin-dev/getlumin-dev-2026-12-08T212121.png
security:
- kind: domain-security
  name: Lumin Domain Security
  slug: getlumin-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getlumin-dev
tags:
- Monitoring
- Docker
- DevOps
- Software-as-a-Service
- Small Teams
website: https://getlumin.dev/
---
