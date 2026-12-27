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
  band: human-only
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/ergodex-ai/hosts/ergodex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ergodex-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ergodex-ai/integrations/ergodex-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ergodex-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ergodex-ai/vendors/ergodex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ergodex-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ergodex-ai/security/ergodex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ergodex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ergodex.ai
- group: operate
  title: ''
  type: Contact
  url: https://ergodex.ai/contact.html
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ergodexlabs
coverage:
  checked: '2026-12-15'
  detail: ergodex.ai is a five-page static site (index, products, partners, terminal, contact) selling EDA design partnerships with no API, docs or SDK links, every conventional contract path (/openapi.json, /docs, /llms.txt) returns 404, api.ergodex.ai does not resolve, and the GitHub org "ergodex" belongs to an unrelated Ergo DEX aggregator (ergodex.io).
  evidence:
  - status: 200
    url: https://ergodex.ai
  - status: 404
    url: https://ergodex.ai/openapi.json
  - status: 404
    url: https://ergodex.ai/docs
  - status: 404
    url: https://ergodex.ai/llms.txt
  - status: 200
    url: https://ergodex.ai/products.html
  - status: 200
    url: https://ergodex.ai/terminal.html
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: 'Ergodex Labs (ergodex.ai, listed in the harvest backlog as Ergodex AI; Y Combinator-backed) is building frontier intelligence for chip design: AI agents that work alongside commercial EDA flows to verify designs, rewrite RTL, explore place-and-route design space, optimize and port design IP (PPA, formal verification, FPGA place and route), and support chiplet and advanced-packaging flows through design partnerships. It also publishes FrontierEDA, a benchmark of frontier AI models on private chip-design tasks. The company publishes no public API, developer documentation or SDKs.'
image: https://ergodex.ai/assets/favicon.png
layout: provider
modified: '2026-12-15'
name: Ergodex Labs
nav: Providers
network: true
overview: Ergodex Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Chip Design, EDA, and Semiconductors.
plans:
- name: Ergodex Labs Plans Pricing
  plan_count: 0
  slug: ergodex-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Ergodex Labs Rate Limits
  slug: ergodex-ai-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ergodex Labs Domain Security
  slug: ergodex-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ergodex-ai
tags:
- Company
- Artificial Intelligence
- Chip Design
- EDA
- Semiconductors
- Hardware Design
- Benchmarks
website: https://ergodex.ai
---
