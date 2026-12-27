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
  score: 13.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.soriaanalytics.com/blog/
- group: auth
  href: https://artifacts.apis.io/soria/security/soria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soria-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/soria/well-known/soria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soria-well-known.yml
- group: other
  href: https://artifacts.apis.io/soria/well-known/soria-robots-content-signal.txt
  title: robots.txt Content-Signal (AIPREF)
  type: ContentSignal
  url: well-known/soria-robots-content-signal.txt
- group: agent
  href: https://artifacts.apis.io/soria/llms/soria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soria-llms.txt
- group: company
  title: Soria Analytics
  type: Website
  url: https://www.soriaanalytics.com
- group: start
  title: Soria App (login / sign in)
  type: SignUp
  url: https://app.soriaanalytics.com
- group: operate
  title: Book a demo
  type: Support
  url: https://cal.com/soria/meetings
- group: company
  title: Careers
  type: Careers
  url: https://www.soriaanalytics.com/careers
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/soriaanalytics/
created: '2026-07-17'
description: Soria is an AI-native financial terminal built for healthcare investors. The platform aggregates financial data from 125+ public and private sources into continuously updated financial models and delivers them through a terminal UI, an MCP server, an API, warehouse sync, and a research feed. Soria targets bulge-bracket banks, boutique research firms, and the largest hedge funds that specialize in the healthcare sector, turning fragmented healthcare and life sciences data into live, analyst-ready models. Backed by Y Combinator. Its public surface is a single-page marketing site; the API and MCP delivery channels are gated to customers and are not publicly documented.
image: https://www.soriaanalytics.com/images/social-preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.soriaanalytics.com over HTTP.
  name: Soria MCP Server
  slug: soria
modified: '2026-10-06'
name: Soria
nav: Providers
network: true
overview: 'Soria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Data, Healthcare, Investment Research, and Market Data.


  Soria''s developer surface includes engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 7.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soria/soria-2026-09-02T160234.png
security:
- kind: domain-security
  name: Soria Domain Security
  slug: soria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soria
tags:
- Company
- Financial Data
- Healthcare
- Investment Research
- Market Data
- Analytics
- Artificial Intelligence
- Financial Terminal
- Hedge Funds
website: https://www.soriaanalytics.com
---
