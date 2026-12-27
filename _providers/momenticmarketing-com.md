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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Momentic Marketing platform, discovered via MCP endpoint.
  name: Momentic Marketing API
  slug: momentic-marketing-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/momenticmarketing-com/llms/momenticmarketing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momenticmarketing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/momenticmarketing-com/a2a/momenticmarketing-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/momenticmarketing-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/momenticmarketing-com/well-known/momenticmarketing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momenticmarketing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/momenticmarketing-com/hosts/momenticmarketing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/momenticmarketing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/momenticmarketing-com/vendors/momenticmarketing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/momenticmarketing-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://momenticmarketing.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momenticmarketing.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://momenticmarketing.com/team
- group: company
  title: ''
  type: Blog
  url: https://momenticmarketing.com/blog
- group: auth
  href: https://artifacts.apis.io/momenticmarketing-com/security/momenticmarketing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momenticmarketing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://momenticmarketing.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation is present but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.momenticmarketing.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Momentic is an international agency based in Milwaukee, Wisconsin, that helps brands become discoverable across search engines and AI platforms like Google, ChatGPT, Gemini, and Claude. They offer SEO, AI search, content strategy, and the Atlas platform to measure and improve organic influence, providing consulting, migrations, and managed content services since 2018.
image: https://cdn.prod.website-files.com/6213ddd7bd3eb80dfdbf1d95/69ee29be7f1af1d0866250d6_3.png
layout: provider
modified: '2026-11-19'
name: Momentic
nav: Providers
network: true
overview: 'Momentic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, SEO, Artificial Intelligence, Content Strategy, and Consulting.


  Momentic''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Momentic Domain Security
  slug: momenticmarketing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: momenticmarketing-com
tags:
- Marketing
- SEO
- Artificial Intelligence
- Content Strategy
- Consulting
website: https://momenticmarketing.com/
---
