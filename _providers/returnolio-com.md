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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Returnolio provides a stock analysis and portfolio tracking API as documented in its public documentation.
  name: Returnolio API
  slug: returnolio-api
- baseURL: https://mcp.returnolio.com
  baseurl_source: declared
  description: 'Returnolio API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Returnolio API
  slug: returnolio-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/returnolio-com/capabilities/returnolio-com-capability-edges.yml
  title: Returnolio Business Capability Map
  type: CapabilityMap
  url: capabilities/returnolio-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/returnolio-com/plans/returnolio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/returnolio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/returnolio-com/rules/returnolio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/returnolio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/returnolio-com/vocabulary/returnolio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/returnolio-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://returnolio.com/legal/vulnerability-disclosure
- group: design
  href: https://artifacts.apis.io/returnolio-com/conformance/returnolio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/returnolio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/returnolio-com/llms/returnolio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/returnolio-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/returnolio-com/well-known/returnolio-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/returnolio-com-security.txt
- group: auth
  href: https://artifacts.apis.io/returnolio-com/well-known/returnolio-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/returnolio-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/returnolio-com/well-known/returnolio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/returnolio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/returnolio-com/hosts/returnolio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/returnolio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/returnolio-com/vendors/returnolio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/returnolio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://returnolio.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://returnolio.com/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://returnolio.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/returnolio-com/security/returnolio-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/returnolio-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/returnolio-com/security/returnolio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/returnolio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://returnolio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://returnolio.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://returnolio.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://returnolio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://returnolio.com/support
coverage:
  checked: '2026-11-23'
  detail: Documentation pages contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://returnolio.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Returnolio provides transparent, research‑driven stock analysis and portfolio tracking tools. It offers free and paid plans, detailed methodology docs, and an open‑source approach to valuation. Users can explore ten actively managed stocks, view backtested performance, and integrate AI via MCP. The service emphasizes transparency, publishing its positions and methodology publicly.
image: https://returnolio.com/opengraph-image?d17b29738c301205
layout: provider
modified: '2026-11-23'
name: Returnolio
nav: Providers
network: true
overview: 'Returnolio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Analysis, Research, Transparency, and Artificial Intelligence.


  The Returnolio catalog on APIs.io includes 1 Spectral governance ruleset.


  Returnolio''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Returnolio Plans Pricing
  plan_count: 4
  slug: returnolio-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Returnolio API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: returnolio-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 30.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Returnolio Domain Security
  slug: returnolio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Returnolio Vulnerability Disclosure
  slug: returnolio-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: returnolio-com
tags:
- Finance
- Stock Analysis
- Research
- Transparency
- Artificial Intelligence
website: https://returnolio.com/
---
