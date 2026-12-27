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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 5
  name: X9 Agentic Access
  operation_count: 73
  slug: x9si-com-agentic-access
  summary_line: 73 operations · 33 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The account API from X9, for account.
  name: X9 Account API
  slug: x9si-com-account-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The daemon API from X9, for daemon.
  name: X9 Daemon API
  slug: x9si-com-daemon-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The host API from X9, for host.
  name: X9 Host API
  slug: x9si-com-host-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The market API from X9, for market.
  name: X9 Market API
  slug: x9si-com-market-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The meta API from X9, for meta.
  name: X9 Meta API
  slug: x9si-com-meta-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The money API from X9, for money.
  name: X9 Money API
  slug: x9si-com-money-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The renter API from X9, for renter.
  name: X9 Renter API
  slug: x9si-com-renter-api
- baseURL: https://prod-api.x9si.com
  baseurl_source: declared
  description: The web API from X9, for web.
  name: X9 Web API
  slug: x9si-com-web-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/x9si-com/agentic-access/x9si-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x9si-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/rules/x9si-com-rules.yml
  title: ''
  type: Spectral
  url: rules/x9si-com-rules.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/json-ld/x9si-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/x9si-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/x9si-com/vocabulary/x9si-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x9si-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/x9si-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/data-model/x9si-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/x9si-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/x9si-com/changelog/x9si-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/x9si-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/conventions/x9si-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/x9si-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/conventions/x9si-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/x9si-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/x9si-com/security/x9si-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/x9si-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/errors/x9si-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x9si-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x9si-com/conformance/x9si-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x9si-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x9si-com/llms/x9si-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x9si-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/x9si-com/well-known/x9si-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/x9si-com-security.txt
- group: agent
  href: https://artifacts.apis.io/x9si-com/well-known/x9si-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/x9si-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/x9si-com/hosts/x9si-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x9si-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/x9si-com/vendors/x9si-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x9si-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://x9si.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://x9si.com/hosts/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/x9si
- group: auth
  href: https://artifacts.apis.io/x9si-com/authentication/x9si-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/x9si-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/x9si-com/security/x9si-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/x9si-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/x9si-com/security/x9si-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x9si-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x9si.com
- group: docs
  title: ''
  type: Documentation
  url: https://x9si.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://x9si.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x9si.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://x9si.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://x9si.com/pricing/
created: '2026-12-07'
description: X9 operates a GPU marketplace tailored for AI agents, offering searchable GPU inventory, quote generation, and rental capabilities with spending caps per agent key. The platform enforces hard spending limits, provides no compute charge if a machine never becomes ready, and includes detailed billing rules and pilot signup for renters. Documentation, API reference, and llms.txt guide developers in integrating the service.
image: https://x9si.com/assets/brand/og.png?v=a628e86235b8
jsonld:
- class_count: 1
  name: X9Si Com Context
  property_count: 2
  slug: x9si-com-context
layout: provider
modified: '2026-12-07'
name: X9
nav: Providers
network: true
overview: 'X9 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Daemon API, Host API, and 5 more. Tagged areas include GPU Marketplace, AI Agents, Billing, and Developer API.


  The X9 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  X9''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, and 23 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: X9 API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: x9si-com-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: X9 Authentication
  slug: x9si-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: X9 Domain Security
  slug: x9si-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: X9 Vulnerability Disclosure
  slug: x9si-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: x9si-com-create-account
  slug: x9si-com-create-account
  url: https://artifacts.apis.io/x9si-com/skills/x9si-com-create-account.md
- name: x9si-com-host-register-and-list
  slug: x9si-com-host-register-and-list
  url: https://artifacts.apis.io/x9si-com/skills/x9si-com-host-register-and-list.md
- name: x9si-com-money-add-funds
  slug: x9si-com-money-add-funds
  url: https://artifacts.apis.io/x9si-com/skills/x9si-com-money-add-funds.md
- name: x9si-com-register-and-heartbeat
  slug: x9si-com-register-and-heartbeat
  url: https://artifacts.apis.io/x9si-com/skills/x9si-com-register-and-heartbeat.md
- name: x9si-com-rent-instance
  slug: x9si-com-rent-instance
  url: https://artifacts.apis.io/x9si-com/skills/x9si-com-rent-instance.md
slug: x9si-com
tags:
- GPU Marketplace
- AI Agents
- Billing
- Developer API
website: https://x9si.com
---
