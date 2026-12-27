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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    operation_distinctiveness: false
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Corgea API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Corgea API
  slug: corgea-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/corgea/plans/corgea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corgea-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corgea/rules/corgea-rules.yml
  title: ''
  type: Spectral
  url: rules/corgea-rules.yml
- group: design
  href: https://artifacts.apis.io/corgea/vocabulary/corgea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corgea-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/corgea/conformance/corgea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corgea-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corgea/llms/corgea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corgea-llms.txt
- group: other
  href: https://artifacts.apis.io/corgea/a2a/corgea-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/corgea-a2a.yml
- group: agent
  href: https://artifacts.apis.io/corgea/well-known/corgea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corgea-well-known.yml
- group: other
  href: https://artifacts.apis.io/corgea/hosts/corgea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corgea-hosts.yml
- group: other
  href: https://artifacts.apis.io/corgea/vendors/corgea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corgea-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://corgea.com/newsroom
- group: auth
  href: https://artifacts.apis.io/corgea/security/corgea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corgea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corgea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corgea.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://corgea.com/pricing
- group: auth
  title: ''
  type: TrustCenter
  url: https://corgea.com/trust-center
- group: company
  title: ''
  type: Blog
  url: https://corgea.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://corgea.com/solutions/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Corgea
coverage:
  checked: '2026-12-18'
  detail: Docs are available at https://docs.corgea.app/ but no OpenAPI, GraphQL, AsyncAPI, or other spec could be located.
  evidence:
  - status: 200
    url: https://docs.corgea.app/
  - status: 301
    url: https://api.corgea.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Corgea is an application security platform that finds, triages, and fixes vulnerabilities across code, packages, infrastructure, and containers. It offers AI‑powered static analysis, IaC scanning, container scanning, secrets detection, attack‑surface mapping, and developer‑experience tools to help teams secure their software supply chain efficiently.
image: https://corgea.com/screenshot.svg
layout: provider
modified: '2026-12-14'
name: Corgea
nav: Providers
network: true
overview: 'Corgea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Application Security, DevSecOps, Vulnerability Management, Artificial Intelligence, and Cloud.


  The Corgea catalog on APIs.io includes 1 Spectral governance ruleset.


  Corgea''s developer surface includes documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Corgea Plans Pricing
  plan_count: 4
  slug: corgea-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Corgea API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: corgea-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 24.0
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
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Corgea Domain Security
  slug: corgea-domain-security
  summary_line: TLSv1.3 · DMARC
slug: corgea
tags:
- Application Security
- DevSecOps
- Vulnerability Management
- Artificial Intelligence
- Cloud
website: https://www.corgea.com/
---
