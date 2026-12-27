---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CLI developer reference
  name: NeuroDock API
  slug: neurodock-api
- description: 'NeuroDock API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NeuroDock API
  slug: neurodock-org-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/neurodock-org/rules/neurodock-org-rules.yml
  title: ''
  type: Spectral
  url: rules/neurodock-org-rules.yml
- group: design
  href: https://artifacts.apis.io/neurodock-org/vocabulary/neurodock-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neurodock-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neurodock-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/neurodock-org/cli/neurodock-org-cli.yml
  title: ''
  type: CLI
  url: cli/neurodock-org-cli.yml
- group: auth
  href: https://artifacts.apis.io/neurodock-org/authentication/neurodock-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neurodock-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/neurodock-org/conformance/neurodock-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neurodock-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/neurodock-org/hosts/neurodock-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurodock-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/neurodock-org/vendors/neurodock-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neurodock-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/neurodock-org/packages/neurodock-org-packages.yml
  title: ''
  type: SDKs
  url: packages/neurodock-org-packages.yml
- group: build
  href: https://artifacts.apis.io/neurodock-org/packages/neurodock-org-packages.yml
  title: ''
  type: Packages
  url: packages/neurodock-org-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neurodock.org/legal/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://neurodock.org/reference/cli/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.neurodock.org/getting-started/im-tired/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neurodock.org/
- group: auth
  href: https://artifacts.apis.io/neurodock-org/security/neurodock-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurodock-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neurodock.org/
created: '2026-11-19'
description: NeuroDock is an AI‑powered cognitive substrate that helps neurodivergent professionals manage memory, focus, and scheduling. It offers MCP servers for time‑tracking, graph‑based memory, task fractionation, translation, and guardrails, all installable via npm and PyPI. The platform is open‑source under AGPL‑3.0‑or‑later and aims to reduce mental load.
image: https://neurodock.org/og-image.svg
layout: provider
modified: '2026-11-19'
name: NeuroDock
nav: Providers
network: true
overview: 'NeuroDock is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Neurodiversity, Productivity, and Open Source.


  The NeuroDock catalog on APIs.io includes 1 Spectral governance ruleset.


  NeuroDock''s developer surface includes CLI, authentication, API reference, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: NeuroDock API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: neurodock-org-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 62.1
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 25.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NeuroDock Authentication
  slug: neurodock-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NeuroDock Domain Security
  slug: neurodock-org-domain-security
  summary_line: TLSv1.3
slug: neurodock-org
tags:
- Company
- Artificial Intelligence
- Neurodiversity
- Productivity
- Open Source
website: https://neurodock.org/
---
