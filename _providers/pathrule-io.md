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
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public discovery endpoints for agents and automated clients.
  name: Pathrule Public Discovery API
  slug: pathrule-public-discovery-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/pathrule-io/rules/pathrule-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pathrule-io-rules.yml
- group: commercial
  href: https://artifacts.apis.io/pathrule-io/plans/pathrule-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pathrule-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/pathrule-io/cli/pathrule-io-cli.yml
  title: ''
  type: CLI
  url: cli/pathrule-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/pathrule-io/changelog/pathrule-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pathrule-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pathrule-io/conformance/pathrule-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pathrule-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pathrule-io/llms/pathrule-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathrule-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pathrule-io/well-known/pathrule-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pathrule-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pathrule-io/hosts/pathrule-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pathrule-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathrule-io/vendors/pathrule-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pathrule-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pathrule-io/packages/pathrule-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pathrule-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pathrule-io/packages/pathrule-io-packages.yml
  title: ''
  type: Packages
  url: packages/pathrule-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pathrule.io/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://www.pathrule.io/status
- group: auth
  title: ''
  type: Security
  url: https://www.pathrule.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pathrule.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pathrule.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pathrule
- group: docs
  title: ''
  type: Documentation
  url: https://www.pathrule.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pathrule.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pathrule.io/docs/start/quickstart
- group: auth
  href: https://artifacts.apis.io/pathrule-io/security/pathrule-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pathrule-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pathrule-io/security/pathrule-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathrule-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathrule.io/
created: '2026-11-20'
description: Pathrule provides an intelligence layer for coding agents, enabling developers and teams to retain and apply learned knowledge, rules, and scopes to AI‑assisted coding tasks. It acts as a memory and rule store, delivering only the context each agent needs without replacing existing tools. The platform bridges design principles with AI coding assistants, offering shared tokens, components, and scoped knowledge to improve productivity and maintainability across projects.
image: https://www.pathrule.io/favicon.png
layout: provider
modified: '2026-11-20'
name: Pathrule
nav: Providers
network: true
overview: 'Pathrule publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Pathrule catalog on APIs.io includes 1 Spectral governance ruleset.


  Pathrule''s developer surface includes CLI, changelog, pricing, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: Pathrule Plans Pricing
  plan_count: 4
  slug: pathrule-io-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Pathrule API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: pathrule-io-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Pathrule Domain Security
  slug: pathrule-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pathrule Vulnerability Disclosure
  slug: pathrule-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: pathrule-io
tags:
- Company
website: https://pathrule.io/
---
