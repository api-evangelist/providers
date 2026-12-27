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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Sombra platform providing web page saving, collections, and AI tool integration.
  name: Sombra API
  slug: sombra-api
- description: 'Sombra API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sombra API
  slug: sombra-so-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/sombra-so/capabilities/sombra-so-capability-edges.yml
  title: Sombra Business Capability Map
  type: CapabilityMap
  url: capabilities/sombra-so-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sombra-so/rules/sombra-so-rules.yml
  title: ''
  type: Spectral
  url: rules/sombra-so-rules.yml
- group: design
  href: https://artifacts.apis.io/sombra-so/vocabulary/sombra-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sombra-so-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/sombra-so/authentication/sombra-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sombra-so-authentication.yml
- group: design
  href: https://artifacts.apis.io/sombra-so/conformance/sombra-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sombra-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sombra-so/llms/sombra-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sombra-so-llms.txt
- group: other
  href: https://artifacts.apis.io/sombra-so/a2a/sombra-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sombra-so-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sombra-so/well-known/sombra-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sombra-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/sombra-so/hosts/sombra-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sombra-so-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sombra.so/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://sombra.so/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sombra.so/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://sombra.so/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sombra-hq
- group: docs
  title: ''
  type: Documentation
  url: https://sombra.so/docs
- group: company
  title: ''
  type: Blog
  url: https://sombra.so/blog
- group: auth
  href: https://artifacts.apis.io/sombra-so/security/sombra-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sombra-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sombra-so/security/sombra-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sombra-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sombra.so/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://sombra.so/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Sombra offers a web‑based platform that lets users save web pages and notes, organize them into collections, and distill the content into reusable context for AI agents. It provides features such as versioned markdown archives, team workspaces, and integration with AI tools via MCP. The service is aimed at developers and teams that need to manage research, documentation, and project specifications.
image: https://sombra.so/img/sombra-logo.png
layout: provider
modified: '2026-11-25'
name: Sombra
nav: Providers
network: true
overview: 'Sombra is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Integration, Developer Tools, and Documentation.


  The Sombra catalog on APIs.io includes 1 Spectral governance ruleset.


  Sombra''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Sombra API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: sombra-so-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 23.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 13.1
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sombra Authentication
  slug: sombra-so-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sombra Domain Security
  slug: sombra-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sombra Vulnerability Disclosure
  slug: sombra-so-vulnerability-disclosure
  summary_line: no policy recorded
slug: sombra-so
tags:
- AI Integration
- Developer Tools
- Documentation
website: https://sombra.so/
---
