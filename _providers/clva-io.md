---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    mcp_server: documented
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CLVA ratings, fixtures and the CLVA Record as static JSON files, free to read and updated with every site build, covering football ratings, today's and upcoming football fixtures with predicted scores
  name: CLVA Data Feeds
  slug: clva-data-feeds
- description: 'Free, read-only, no-login remote MCP connector (Streamable HTTP) named "CLVA Ratings + Predictions", exposing nine tools for football and NFL fixtures, matches, team profiles, the CLVA Record and the '
  name: CLVA MCP Server
  slug: clva-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/clva-io/plans/clva-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clva-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clva-io/conventions/clva-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clva-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clva-io/authentication/clva-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clva-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/clva-io/llms/clva-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clva-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/clva-io/mcp/clva-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clva-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/clva-io/hosts/clva-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clva-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clva-io/integrations/clva-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clva-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clva-io/vendors/clva-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clva-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clva-io/security/clva-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clva-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clva.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clva.io/data/
- group: start
  title: ''
  type: GettingStarted
  url: https://clva.io/ai/
- group: operate
  title: ''
  type: FAQ
  url: https://clva.io/faq/
- group: company
  title: ''
  type: About
  url: https://clva.io/about/
- group: company
  title: ''
  type: Newsroom
  url: https://clva.io/media/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clva.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clva.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://clva.io/llms.txt
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CLVAnalytics
- group: other
  title: ''
  type: Email
  url: mailto:info@clva.io
created: '2026-12-24'
description: CLVA (CLV Analytics) is an independent sports ratings, research and prediction company that rates European football teams and NFL teams on one scale, publishing predicted scores, predicted goals and win chances for every match, plus a timestamped public Record of every prediction. Its ratings, fixtures and Record are published as free JSON data feeds, and the same data is open to AI assistants through a free, read-only remote MCP connector (CLVA Ratings + Predictions).
examples:
- key_count: 3
  name: CLVA Ratings + Predictions Mcp Initialize
  slug: clva-io-mcp-initialize
- key_count: 3
  name: CLVA Ratings + Predictions Mcp Tools List
  slug: clva-io-mcp-tools-list
image: https://clva.io/img/og-main.png?v=20261219
layout: provider
mcp_servers:
- description: Free, read-only, no-login remote MCP connector (Streamable HTTP) published by CLVA (CLV Analytics), exposing nine tools for football and NFL fixtures, matches, team profiles, the CLVA Record and the f
  name: CLVA Ratings + Predictions MCP Server
  slug: clva-ratings-predictions-mcp-server
modified: '2026-12-24'
name: CLVA Ratings + Predictions
nav: Providers
network: true
overview: 'CLVA Ratings + Predictions is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Sports Analytics, Football, and NFL.


  CLVA Ratings + Predictions'' developer surface includes authentication, documentation, getting-started guide, FAQ, YouTube channel, and 15 more developer resources.'
plans:
- name: CLVA Ratings + Predictions Plans Pricing
  plan_count: 1
  slug: clva-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: CLVA Ratings + Predictions Rate Limits
  slug: clva-io-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 20.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CLVA Ratings + Predictions Authentication
  slug: clva-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CLVA Ratings + Predictions Domain Security
  slug: clva-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clva-io
tags:
- Company
- Sports
- Sports Analytics
- Football
- NFL
- Predictions
- Ratings
- MCP
- Open Data
website: https://clva.io/
---
