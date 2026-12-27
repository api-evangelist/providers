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
    agent_skills: partial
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Supplementary Trading API operations maintained in the repository.
  name: Trading API Supplement
  slug: trading-api-supplement
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/longbridge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/longbridge-com/conformance/longbridge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/longbridge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/longbridge-com/llms/longbridge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/longbridge-com-llms.txt
- group: other
  href: https://artifacts.apis.io/longbridge-com/hosts/longbridge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/longbridge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/longbridge-com/vendors/longbridge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/longbridge-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://longbridge.com/sg/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://longbridge.com/sg/newsroom/press-release
- group: auth
  href: https://artifacts.apis.io/longbridge-com/security/longbridge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/longbridge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://longbridge.com/
- group: operate
  title: ''
  type: Support
  url: https://longbridge.com/us/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assets.lbkrs.com/uploads/aae7c42b-5f4a-4e75-aebc-529e028e1595/Privacy-Policy-final-10-19-2026.pdf
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/longbridge/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/longbridge/extras-skills
created: '2026-11-17'
description: Longbridge is an AI‑powered investing platform offering personalized investment agents that analyze portfolios, suggest opportunities, and help users build trade plans. Backed by Long Bridge Securities LLC, a FINRA/SIPC‑registered broker‑dealer, it provides commission‑free U.S. stocks, ETFs and options, with rewards programs and a focus on AI‑driven decision support for both novice and experienced investors.
image: https://assets.lbctrl.com/uploads/b510b04f-9238-4fe0-b39d-11e076876ac1/longbridge-og.png!web
layout: provider
modified: '2026-11-17'
name: Longbridge
nav: Providers
network: true
overview: 'Longbridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Artificial Intelligence, Investing, Brokerage, and Platform.


  Longbridge''s developer surface includes pricing, support, and 11 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.6
      score: 8.4
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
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
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/longbridge-com/longbridge-com-2026-12-08T225254.png
security:
- kind: domain-security
  name: Longbridge Domain Security
  slug: longbridge-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: longbridge-com
tags:
- Fintech
- Artificial Intelligence
- Investing
- Brokerage
- Platform
website: https://longbridge.com/
---
