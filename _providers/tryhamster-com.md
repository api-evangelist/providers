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
    cli: quarter
    consent_identity: deployed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hamster API provides AI‑native planning capabilities for product teams. Documentation is at https://tryhamster.com/docs.
  name: Hamster API
  slug: hamster-api
- baseURL: https://tryhamster.com
  baseurl_source: declared
  description: Hamster API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Hamster API
  slug: tryhamster-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tryhamster-com/plans/tryhamster-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryhamster-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryhamster-com/rules/tryhamster-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryhamster-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryhamster-com/vocabulary/tryhamster-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryhamster-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/tryhamster-com/cli/tryhamster-com-cli.yml
  title: ''
  type: CLI
  url: cli/tryhamster-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/tryhamster-com/changelog/tryhamster-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tryhamster-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/tryhamster-com/conformance/tryhamster-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryhamster-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryhamster-com/llms/tryhamster-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryhamster-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tryhamster-com/well-known/tryhamster-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryhamster-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryhamster-com/hosts/tryhamster-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryhamster-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryhamster-com/vendors/tryhamster-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryhamster-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tryhamster.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryhamster.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryhamster.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tryhamster.com/pricing
- group: start
  title: ''
  type: Login
  url: https://tryhamster.com/auth/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tryhamster.com/for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://tryhamster.com/docs/hamster-studio/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tryhamster.com/
- group: auth
  href: https://artifacts.apis.io/tryhamster-com/security/tryhamster-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryhamster-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryhamster.com/
coverage:
  checked: '2026-11-27'
  detail: Developer documentation pages are served as JavaScript‑rendered single‑page apps, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://tryhamster.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Hamster is an AI‑native planning platform that helps product teams turn strategic goals into concrete initiatives and deliver work efficiently. It offers AI‑driven strategy generation, initiative tracking, and collaborative execution tools for software development and product management.
image: https://tryhamster.com/images/og-image.png
layout: provider
modified: '2026-11-27'
name: Hamster
nav: Providers
network: true
overview: 'Hamster is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Goals, Initiatives, Briefs, Plans, and Cloud Agents.


  The Hamster catalog on APIs.io includes 1 Spectral governance ruleset.


  Hamster''s developer surface includes CLI, changelog, pricing, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Hamster Plans Pricing
  plan_count: 3
  slug: tryhamster-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Hamster API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: tryhamster-com-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 37.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 13.3
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 38.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hamster Domain Security
  slug: tryhamster-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryhamster-com
tags:
- Goals
- Initiatives
- Briefs
- Plans
- Cloud Agents
- Collaboration
- AI Agents
website: https://tryhamster.com/
---
