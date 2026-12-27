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
    agent_skills: false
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RadPod API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-22); not the provider''s own document.'
  name: RadPod API
  slug: radpod-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/radpod/plans/radpod-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radpod-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/radpod/rules/radpod-rules.yml
  title: ''
  type: Spectral
  url: rules/radpod-rules.yml
- group: design
  href: https://artifacts.apis.io/radpod/vocabulary/radpod-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/radpod-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/radpod/cli/radpod-cli.yml
  title: ''
  type: CLI
  url: cli/radpod-cli.yml
- group: operate
  href: https://artifacts.apis.io/radpod/changelog/radpod-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/radpod-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getcompound.ai/security
- group: auth
  href: https://artifacts.apis.io/radpod/authentication/radpod-authentication.yml
  title: ''
  type: Authentication
  url: authentication/radpod-authentication.yml
- group: design
  href: https://artifacts.apis.io/radpod/conformance/radpod-conformance.yml
  title: ''
  type: Conformance
  url: conformance/radpod-conformance.yml
- group: agent
  href: https://artifacts.apis.io/radpod/llms/radpod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radpod-llms.txt
- group: other
  href: https://artifacts.apis.io/radpod/hosts/radpod-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radpod-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcompound.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://getcompound.ai/help
- group: auth
  title: ''
  type: Security
  url: https://getcompound.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcompound.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getcompound.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://getcompound.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://getcompound.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://getcompound.ai/help/getting-started-overview
- group: auth
  href: https://artifacts.apis.io/radpod/security/radpod-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/radpod-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/radpod/security/radpod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radpod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcompound.ai/
created: '2026-10-22'
description: RadPod, operating as Compound, provides an AI platform for buy‑side finance, turning data rooms, filings, PDFs and Excel models into finished analyses, decks, and memos. The service leverages advanced large language models to automate financial research, offering secure, high‑performance AI agents that help firms accelerate decision‑making and reduce manual effort.
image: https://getcompound.ai/og-compound-v2.png
layout: provider
modified: '2026-10-22'
name: RadPod
nav: Providers
network: true
overview: 'RadPod is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Platform, and Automation.


  The RadPod catalog on APIs.io includes 1 Spectral governance ruleset.


  RadPod''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: RadPod Plans Pricing
  plan_count: 6
  slug: radpod-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: RadPod API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: radpod-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 37.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 12.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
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
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/radpod/radpod-2026-11-03T141902.png
security:
- kind: authentication
  name: RadPod Authentication
  slug: radpod-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: RadPod Domain Security
  slug: radpod-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: RadPod Trust Center
  slug: radpod-trust-center
  summary_line: SOC 2, GDPR
slug: radpod
tags:
- Company
- Artificial Intelligence
- Finance
- Platform
- Automation
website: https://getcompound.ai/
---
