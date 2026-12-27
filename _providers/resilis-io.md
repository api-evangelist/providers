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
    operation_distinctiveness: distinct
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Resilis provides app hosting and deployment APIs documented at the Resilis documentation site.
  name: Resilis API
  slug: resilis-api
- description: 'Resilis API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Resilis API
  slug: resilis-io-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/resilis-io/plans/resilis-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resilis-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/resilis-io/rules/resilis-io-rules.yml
  title: ''
  type: Spectral
  url: rules/resilis-io-rules.yml
- group: design
  href: https://artifacts.apis.io/resilis-io/vocabulary/resilis-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resilis-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/resilis-io/conformance/resilis-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resilis-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resilis-io/llms/resilis-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resilis-io-llms.txt
- group: other
  href: https://artifacts.apis.io/resilis-io/hosts/resilis-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resilis-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/resilis-io/vendors/resilis-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resilis-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/resilis-io/packages/resilis-io-packages.yml
  title: ''
  type: SDKs
  url: packages/resilis-io-packages.yml
- group: build
  href: https://artifacts.apis.io/resilis-io/packages/resilis-io-packages.yml
  title: ''
  type: Packages
  url: packages/resilis-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.resilis.io
- group: auth
  title: ''
  type: Security
  url: https://resilis.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://resilis.io/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resilis
- group: auth
  href: https://artifacts.apis.io/resilis-io/security/resilis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resilis-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resilis.io/
- group: docs
  title: ''
  type: Documentation
  url: https://resilis.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://resilis.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resilis.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resilis.io/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/resilis-io/security/resilis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resilis-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resilis.io/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are client‑side rendered JavaScript with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://resilis.io/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Resilis provides app hosting tailored for developers and AI agents, offering features like point‑in‑time restore, production approvals, and seamless integration with AI tools. Their platform supports collaborative development, robust data protection, and flexible deployment workflows, aiming to simplify cloud operations for modern software teams.
image: https://resilis.io/social/resilis.png
layout: provider
modified: '2026-11-23'
name: Resilis
nav: Providers
network: true
overview: 'Resilis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Artificial Intelligence, Cloud, and Developers.


  The Resilis catalog on APIs.io includes 1 Spectral governance ruleset.


  Resilis'' developer surface includes getting-started guide, documentation, pricing, and 18 more developer resources.'
plans:
- name: Resilis Plans Pricing
  plan_count: 3
  slug: resilis-io-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Resilis API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: resilis-io-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resilis Domain Security
  slug: resilis-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: resilis-io
tags:
- Company
- Hosting
- Artificial Intelligence
- Cloud
- Developers
website: https://resilis.io/
---
