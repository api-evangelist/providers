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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Chkk provides an Agentic Lifecycle Management Platform for cloud native projects. Documentation is available at the Docs page.
  name: Chkk API
  slug: chkk-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/chkk/plans/chkk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chkk-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/chkk/cli/chkk-cli.yml
  title: ''
  type: CLI
  url: cli/chkk-cli.yml
- group: auth
  href: https://artifacts.apis.io/chkk/authentication/chkk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chkk-authentication.yml
- group: design
  href: https://artifacts.apis.io/chkk/conformance/chkk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chkk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chkk/llms/chkk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chkk-llms.txt
- group: other
  href: https://artifacts.apis.io/chkk/a2a/chkk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chkk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chkk/well-known/chkk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chkk-well-known.yml
- group: other
  href: https://artifacts.apis.io/chkk/hosts/chkk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chkk-hosts.yml
- group: other
  href: https://artifacts.apis.io/chkk/vendors/chkk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chkk-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.chkk.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.chkk.io/security/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.chkk.io/security/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chkk.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chkk-io
- group: company
  title: ''
  type: Blog
  url: https://www.chkk.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chkk.io/overview/quickstart-chkk-cli
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chkk.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chkk.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/chkk/security/chkk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chkk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chkk.io/
- group: commercial
  href: https://artifacts.apis.io/chkk/terms/chkk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chkk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chkk/privacy/chkk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chkk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chkk/eligibility/chkk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chkk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chkk/ai-preferences/chkk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chkk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chkk/data-license/chkk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chkk-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.chkk.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.chkk.io/.well-known/skills/index.json
coverage:
  checked: '2026-10-23'
  detail: Docs page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.chkk.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: Chkk provides an agentic lifecycle management platform for cloud‑native software that automates research, analysis, planning, and execution of upgrades and risk assessments. It targets enterprises that run Kubernetes clusters and use open‑source projects such as Istio, Keycloak, and Consul, helping them generate IaC pull requests, detect breaking changes, and streamline upgrade workflows.
image: https://cdn.prod.website-files.com/6536b19a1bb2f6693bdaa5b8/6536b19a1bb2f6693bdaa58c_Hero_Updated.webp
layout: provider
modified: '2026-10-23'
name: Chkk
nav: Providers
network: true
overview: 'Chkk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lifecycle Management, Kubernetes, Cloud-Native, and Enterprise Software.


  Chkk''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: Chkk Plans Pricing
  plan_count: 3
  slug: chkk-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.4
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chkk/chkk-2026-11-03T124057.png
security:
- kind: authentication
  name: Chkk Authentication
  slug: chkk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chkk Domain Security
  slug: chkk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: chkk
tags:
- Lifecycle Management
- Kubernetes
- Cloud-Native
- Enterprise Software
website: https://www.chkk.io/
---
