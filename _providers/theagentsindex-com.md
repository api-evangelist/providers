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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides pricing data and analysis of AI agents across support, voice, coding, and sales domains. Documentation is available at the website's blog section.
  name: The Agents Index API
  slug: the-agents-index-api
- description: The Agents Index API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: The Agents Index API
  slug: theagentsindex-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/theagentsindex-com/plans/theagentsindex-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theagentsindex-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/theagentsindex-com/rules/theagentsindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theagentsindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theagentsindex-com/vocabulary/theagentsindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theagentsindex-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/theagentsindex-com/security/theagentsindex-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/theagentsindex-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/theagentsindex-com/conformance/theagentsindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theagentsindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theagentsindex-com/llms/theagentsindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theagentsindex-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/theagentsindex-com/well-known/theagentsindex-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theagentsindex-com-security.txt
- group: agent
  href: https://artifacts.apis.io/theagentsindex-com/well-known/theagentsindex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theagentsindex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theagentsindex-com/hosts/theagentsindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theagentsindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theagentsindex-com/vendors/theagentsindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theagentsindex-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/theagentsindex-com/security/theagentsindex-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theagentsindex-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theagentsindex-com/security/theagentsindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theagentsindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theagentsindex.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://theagentsindex.com/what-they-do
- group: operate
  title: ''
  type: Support
  url: https://theagentsindex.com/contact
- group: company
  title: ''
  type: Blog
  url: https://theagentsindex.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theagentsindex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theagentsindex.com/privacy
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the API host or docs host.
  evidence:
  - status: 0
    url: https://api.theagentsindex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: The Agents Index researches and publishes the cost per unit of work for AI agents across support, voice, coding, and sales domains. It aggregates pricing data from makers’ own pricing pages, applies a consistent methodology, and provides a searchable index to help managers compare agent costs and make budgeting decisions.
image: https://theagentsindex.com/q1eb6f6/fp0ndq/index.png
layout: provider
modified: '2026-11-26'
name: The Agents Index
nav: Providers
network: true
overview: 'The Agents Index is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Pricing, Index, Research, and Agents.


  The The Agents Index catalog on APIs.io includes 1 Spectral governance ruleset.


  The Agents Index''s developer surface includes getting-started guide, support, engineering blog, and 15 more developer resources.'
plans:
- name: The Agents Index Plans Pricing
  plan_count: 6
  slug: theagentsindex-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: The Agents Index API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: theagentsindex-com-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 26.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.18
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 28.2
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
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Agents Index Domain Security
  slug: theagentsindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: The Agents Index Vulnerability Disclosure
  slug: theagentsindex-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: theagentsindex-com
tags:
- Artificial Intelligence
- Pricing
- Index
- Research
- Agents
website: https://theagentsindex.com/
---
