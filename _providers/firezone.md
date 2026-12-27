---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/firezone/plans/firezone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firezone-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firezone/rules/firezone-rules.yml
  title: ''
  type: Spectral
  url: rules/firezone-rules.yml
- group: design
  href: https://artifacts.apis.io/firezone/json-ld/firezone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firezone-context.jsonld
- group: design
  href: https://artifacts.apis.io/firezone/vocabulary/firezone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firezone-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firezone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firezone/data-model/firezone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firezone-data-model.yml
- group: build
  href: https://artifacts.apis.io/firezone/cli/firezone-cli.yml
  title: ''
  type: CLI
  url: cli/firezone-cli.yml
- group: design
  href: https://artifacts.apis.io/firezone/errors/firezone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firezone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firezone/conformance/firezone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firezone-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firezone/well-known/firezone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firezone-well-known.yml
- group: other
  href: https://artifacts.apis.io/firezone/hosts/firezone-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/firezone-hosts.yml
- group: other
  href: https://artifacts.apis.io/firezone/vendors/firezone-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/firezone-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firezone.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://www.firezone.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://firezone.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firezone.dev/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firezone.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firezone
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.firezone.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.firezone.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.firezone.dev/kb/reference/ports
- group: start
  title: ''
  type: GettingStarted
  url: https://www.firezone.dev/kb/quickstart
- group: auth
  href: https://artifacts.apis.io/firezone/security/firezone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firezone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.firezone.dev
coverage:
  checked: '2026-12-23'
  detail: Documentation page https://www.firezone.dev/kb/automate/rest-api provides API info but no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.firezone.dev/kb/automate/rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Firezone provides a zero‑trust access platform that lets teams securely connect to servers, applications, and devices using WireGuard®‑based VPN technology. Founded in 2021, the company offers cloud‑hosted and self‑hosted solutions, with features such as granular resource‑level policies, multi‑factor authentication, audit logging, and a public REST API for automation. Backed by Y Combinator and trusted by security teams worldwide, Firezone aims to simplify secure network access while delivering high performance and compliance.
image: https://www.firezone.dev/opengraph-image?8e8147f2e6c7bb5f
jsonld:
- class_count: 120
  name: Firezone Context
  property_count: 381
  slug: firezone-context
layout: provider
modified: '2026-12-16'
name: Firezone
nav: Providers
network: true
overview: 'Firezone publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, VPN, Zero Trust, and Cloud.


  The Firezone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firezone''s developer surface includes CLI, support, pricing, changelog, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: Firezone Plans Pricing
  plan_count: 4
  slug: firezone-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Firezone API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 9
  slug: firezone-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 32.3
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 36.6
    discoverability: 58.9
    operational_transparency: 33.3
  previous_composite: 3.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Firezone Domain Security
  slug: firezone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: firezone-gateway-lifecycle
  slug: firezone-gateway-lifecycle
  url: https://artifacts.apis.io/firezone/skills/firezone-gateway-lifecycle.md
- name: firezone-manage-resources
  slug: firezone-manage-resources
  url: https://artifacts.apis.io/firezone/skills/firezone-manage-resources.md
slug: firezone
tags:
- Company
- Security
- VPN
- Zero Trust
- Cloud
website: https://www.firezone.dev
---
