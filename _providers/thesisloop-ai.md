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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/thesisloop-ai/llms/thesisloop-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thesisloop-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/thesisloop-ai/well-known/thesisloop-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thesisloop-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/thesisloop-ai/hosts/thesisloop-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thesisloop-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/thesisloop-ai/vendors/thesisloop-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thesisloop-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://thesisloop.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://thesisloop.ai/rankings/us/management
- group: auth
  href: https://artifacts.apis.io/thesisloop-ai/security/thesisloop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesisloop-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesisloop.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://thesisloop.ai/about
- group: docs
  title: ''
  type: APIReference
  url: https://thesisloop.ai/methodology
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesisloop.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesisloop.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://thesisloop.ai/faqs
coverage:
  checked: '2026-11-27'
  detail: The site provides a SaaS product with no public developer program or API.
  evidence:
  - status: 200
    url: https://thesisloop.ai/
  reason: tenant-only
  state: none
created: '2026-11-26'
description: ThesisLoop provides AI‑generated investment research for US public equities, delivering structured theses on management credibility, business model, growth prospects, risk and macro scenarios. The platform ingests SEC filings, quarterly reports and other primary sources, cites each insight to the original documents, and offers export to LLMs and custom knowledge. It serves investors, family offices and wealth advisors seeking transparent, source‑backed analysis.
image: https://thesisloop.ai/opengraph-image
layout: provider
modified: '2026-11-26'
name: ThesisLoop
nav: Providers
network: true
overview: 'ThesisLoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Investment, Research, US Equities, and Finance.


  ThesisLoop''s developer surface includes documentation, API reference, support, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.6
      score: 13.4
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ThesisLoop Domain Security
  slug: thesisloop-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thesisloop-ai
tags:
- Artificial Intelligence
- Investment
- Research
- US Equities
- Finance
website: https://thesisloop.ai/
---
