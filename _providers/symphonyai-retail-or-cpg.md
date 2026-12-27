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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Retail and CPG AI platform API
  name: SymphonyAI Retail API
  slug: symphonyai-retail-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/symphonyai-retail-or-cpg/conformance/symphonyai-retail-or-cpg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/symphonyai-retail-or-cpg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/symphonyai-retail-or-cpg/llms/symphonyai-retail-or-cpg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/symphonyai-retail-or-cpg-llms.txt
- group: other
  href: https://artifacts.apis.io/symphonyai-retail-or-cpg/hosts/symphonyai-retail-or-cpg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/symphonyai-retail-or-cpg-hosts.yml
- group: other
  href: https://artifacts.apis.io/symphonyai-retail-or-cpg/vendors/symphonyai-retail-or-cpg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/symphonyai-retail-or-cpg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.symphonyai.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.symphonyai.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.symphonyai.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.symphonyai.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.symphonyai.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.symphonyai.com/get-started
- group: auth
  href: https://artifacts.apis.io/symphonyai-retail-or-cpg/security/symphonyai-retail-or-cpg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symphonyai-retail-or-cpg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.symphonyai.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on any discovered host.
  evidence:
  - status: unreachable
    url: https://api.symphonyai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: SymphonyAI provides vertical AI solutions for retail, CPG, financial services, and industrial operations. Their platform delivers pre‑trained models that drive outcomes in production, helping businesses improve revenue growth, inventory management, and customer experiences across multiple industries. Founded in 2017, SymphonyAI serves thousands of customers worldwide, emphasizing responsible AI and data readiness.
image: https://cdn.prod.website-files.com/69cd6967f180f09bb818bebe/69f24d4298ca0b66a17cb4ac_symphonyai-logo.jpg
layout: provider
modified: '2026-12-14'
name: Symphonyai Retail Or Cpg
nav: Providers
network: true
overview: 'Symphonyai Retail Or Cpg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Retail, Consumer Packaged Goods, and Financial Services.


  Symphonyai Retail Or Cpg''s developer surface includes support, getting-started guide, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Symphonyai Retail Or Cpg Domain Security
  slug: symphonyai-retail-or-cpg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: symphonyai-retail-or-cpg
tags:
- Company
- Artificial Intelligence
- Retail
- Consumer Packaged Goods
- Financial Services
- Industrial
website: https://www.symphonyai.com
---
