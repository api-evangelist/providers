---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Converge provides an AI‑native growth platform with integration points for e‑commerce and marketing tools. Documentation is hosted at docs.runconverge.com. No public machine‑readable contract was foun
  name: Converge API
  slug: converge-api-2
- baseURL: https://app.runconverge.com
  baseurl_source: declared
  description: Converge API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Converge API
  slug: converge-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/converge/rules/converge-rules.yml
  title: ''
  type: Spectral
  url: rules/converge-rules.yml
- group: design
  href: https://artifacts.apis.io/converge/vocabulary/converge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/converge-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/converge/changelog/converge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/converge-changelog.yml
- group: design
  href: https://artifacts.apis.io/converge/conformance/converge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/converge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/converge/llms/converge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/converge-llms.txt
- group: other
  href: https://artifacts.apis.io/converge/a2a/converge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/converge-a2a.yml
- group: agent
  href: https://artifacts.apis.io/converge/well-known/converge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/converge-well-known.yml
- group: other
  href: https://artifacts.apis.io/converge/hosts/converge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/converge-hosts.yml
- group: other
  href: https://artifacts.apis.io/converge/vendors/converge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/converge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.runconverge.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.runconverge.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runconverge.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.runconverge.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-converge
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.runconverge.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.runconverge.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runconverge.com/getting-started/what-is-Converge
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runconverge.com/
- group: auth
  href: https://artifacts.apis.io/converge/security/converge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.runconverge.com
coverage:
  checked: '2026-12-15'
  detail: The provider's documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract was found.
  evidence:
  - status: 200
    url: https://docs.runconverge.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Converge is an AI‑native growth platform for direct‑to‑consumer (DTC) brands. It provides agentic media buying powered by industry‑leading attribution and server‑side tracking, enabling automated campaign optimization and performance insights. The platform combines AI‑driven media planning, real‑time analytics, and seamless integration with e‑commerce ecosystems to help brands scale efficiently.
image: https://www.runconverge.com/assets/og-image.png
layout: provider
modified: '2026-12-14'
name: Converge
nav: Providers
network: true
overview: 'Converge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Advertising, Direct to Consumer, and Growth.


  The Converge catalog on APIs.io includes 1 Spectral governance ruleset.


  Converge''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Converge API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: converge-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 28.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 28.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Converge Domain Security
  slug: converge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: converge
tags:
- Artificial Intelligence
- Marketing
- Advertising
- Direct to Consumer
- Growth
website: http://www.runconverge.com
---
