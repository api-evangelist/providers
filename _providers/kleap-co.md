---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 2
  name: Kleap Agentic Access
  operation_count: 12
  slug: kleap-co-agentic-access
  summary_line: 12 operations · 5 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://kleap.co/api/v1
  baseurl_source: declared
  description: The Account API from Kleap — 1 operation(s) for account.
  name: Kleap Account API
  slug: kleap-co-account-api
- baseURL: https://kleap.co/api/v1
  baseurl_source: declared
  description: The Apps API from Kleap — 5 operation(s) for apps.
  name: Kleap Apps API
  slug: kleap-co-apps-api
- baseURL: https://kleap.co/api/v1
  baseurl_source: declared
  description: The Auth API from Kleap — 2 operation(s) for auth.
  name: Kleap Auth API
  slug: kleap-co-auth-api
- baseURL: https://kleap.co/api/v1
  baseurl_source: declared
  description: The Tasks API from Kleap — 1 operation(s) for tasks.
  name: Kleap Tasks API
  slug: kleap-co-tasks-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/kleap-co/agentic-access/kleap-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kleap-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kleap-co/plans/kleap-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kleap-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/rules/kleap-co-rules.yml
  title: ''
  type: Spectral
  url: rules/kleap-co-rules.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/json-ld/kleap-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kleap-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/kleap-co/vocabulary/kleap-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kleap-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kleap-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/data-model/kleap-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kleap-co-data-model.yml
- group: build
  href: https://artifacts.apis.io/kleap-co/cli/kleap-co-cli.yml
  title: ''
  type: CLI
  url: cli/kleap-co-cli.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/conventions/kleap-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kleap-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/conventions/kleap-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kleap-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kleap-co/security/kleap-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kleap-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kleap-co/authentication/kleap-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kleap-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/errors/kleap-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kleap-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kleap-co/conformance/kleap-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kleap-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kleap-co/llms/kleap-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kleap-co-llms.txt
- group: other
  href: https://artifacts.apis.io/kleap-co/a2a/kleap-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kleap-co-a2a.yml
- group: auth
  href: https://artifacts.apis.io/kleap-co/well-known/kleap-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kleap-co-security.txt
- group: agent
  href: https://artifacts.apis.io/kleap-co/well-known/kleap-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kleap-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/kleap-co/hosts/kleap-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kleap-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/kleap-co/vendors/kleap-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kleap-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kleap.co/tos
- group: operate
  title: ''
  type: Support
  url: https://help.kleap.co/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kleap.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://kleap.co/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kleaphq
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kleap.co/introduction/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://kleap.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://kleap.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kleap.co/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kleap.co/reference
- group: auth
  href: https://artifacts.apis.io/kleap-co/security/kleap-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kleap-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kleap-co/security/kleap-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kleap-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kleap.co/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kleaphq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kleaphq/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kleaphq/kleap-grok-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kleaphq/kleap-gemini-extension
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kleap.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kleap.co/.well-known/skills/index.json
created: '2026-11-13'
description: Kleap is an AI‑powered website and app builder that enables entrepreneurs and businesses to create, launch, and grow digital experiences without coding. The platform offers tools for website building, e‑commerce, landing pages, AI‑generated content, SEO optimization, and ongoing site health monitoring. Kleap’s suite includes AI assistants, QR‑code generators, and integrations for marketing, aiming to simplify online presence and accelerate growth for small to medium enterprises.
image: https://kleap.co/api/og?title=Build%20what%20you%20imagine&subtitle=Apps%2C%20tools%2C%20sites%2C%20logos%2C%20animations%20and%20more
jsonld:
- class_count: 1
  name: Kleap Co Context
  property_count: 1
  slug: kleap-co-context
layout: provider
modified: '2026-11-13'
name: Kleap
nav: Providers
network: true
overview: 'Kleap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Apps API, Auth API, and 1 more. Tagged areas include Artificial Intelligence, Website Builder, No-Code, Entrepreneurship, and Software-as-a-Service.


  The Kleap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kleap''s developer surface includes CLI, authentication, support, pricing, getting-started guide, changelog, engineering blog, and 32 more developer resources.'
plans:
- name: Kleap Plans Pricing
  plan_count: 6
  slug: kleap-co-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Kleap API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: kleap-co-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.39
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 59.7
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kleap-co/kleap-co-2026-12-08T223004.png
security:
- kind: authentication
  name: Kleap Authentication
  slug: kleap-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kleap Domain Security
  slug: kleap-co-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kleap Vulnerability Disclosure
  slug: kleap-co-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: kleap-co-send-message
  slug: kleap-co-send-message
  url: https://artifacts.apis.io/kleap-co/skills/kleap-co-send-message.md
slug: kleap-co
tags:
- Artificial Intelligence
- Website Builder
- No-Code
- Entrepreneurship
- Software-as-a-Service
website: https://kleap.co/
---
