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
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://personetics.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://personetics.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/personetics/security/personetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/personetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://personetics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.personetics.com
- group: company
  title: ''
  type: Blog
  url: https://personetics.com/blog
- group: operate
  title: ''
  type: Support
  url: https://personetics.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://personetics.com/request-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://personetics.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/personetics/llms/personetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/personetics-llms.txt
- group: other
  href: https://artifacts.apis.io/personetics/privacy/personetics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/personetics-privacy-policy.yml
created: '2026-07-17'
description: Personetics is a Cognitive Banking platform that helps banks and financial institutions deliver AI-driven, financial-data-personalized customer engagement and money management. Its products analyze customer transaction data in real time to surface personalized insights, proactive financial guidance, automated savings and cash-flow programs, and self-driving finance experiences embedded inside a bank's own mobile and web channels. Personetics serves hundreds of banks and financial institutions across roughly 30 global markets, reaching an estimated 150 million banking customers, and positions itself as a way for banks to deepen and monetize customer relationships. The platform is delivered as enterprise software integrated into a bank's digital banking stack rather than as a public self-serve developer API; developer and integration material lives in a gated Personetics Documentation Hub.
image: https://personetics.com/wp-content/uploads/2025/03/Personetics-The-Cognitive-Banking-Company.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.personetics.com over HTTP.
  name: Personetics MCP Server
  slug: personetics
modified: '2026-10-06'
name: Personetics
nav: Providers
network: true
overview: 'Personetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Fintech, Financial Services, and Artificial Intelligence.


  Personetics'' developer surface includes engineering blog, documentation, support, signup flow, and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 20.4
      score: 5.4
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/personetics/personetics-2026-09-02T151112.png
security:
- kind: domain-security
  name: Personetics Domain Security
  slug: personetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: personetics
tags:
- Company
- Banking
- Fintech
- Financial Services
- Artificial Intelligence
- Personalization
- Cognitive Banking
- Money Management
- Customer Engagement
- Self-Driving Finance
website: https://personetics.com
---
