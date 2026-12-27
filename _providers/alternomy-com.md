---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only remote MCP server (registry name com.alternomy/calculators) exposing Alternomy's Swedish personal-finance calculators as tools over Streamable HTTP. Stateless and POST-only by design
  name: Alternomy MCP Server
  slug: alternomy-mcp
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/alternomy-com/conventions/alternomy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alternomy-com-conventions.yml
- group: build
  href: https://artifacts.apis.io/alternomy-com/integrations/alternomy-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alternomy-com-integration-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alternomy.com/se/legal/integritetspolicy-cookies
- group: agent
  href: https://artifacts.apis.io/alternomy-com/llms/alternomy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alternomy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/alternomy-com/hosts/alternomy-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alternomy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/alternomy-com/vendors/alternomy-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alternomy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alternomy-com/security/alternomy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alternomy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alternomy.com/
created: '2026-11-01'
description: 'Alternomy is a Swedish personal-finance site offering free, independent calculators that show the true cost, including opportunity cost, of major household decisions in Sweden: renting versus buying a home, negotiating or fixing a mortgage rate, amortising versus investing, private car leasing, electric versus petrol cars, ISK savings goals, unsecured loans and everyday habits, all with 2026 Swedish tax rules built in. The same calculation engine is exposed to AI agents as a public, read-only remote MCP server (com.alternomy/calculators) over Streamable HTTP, with no authentication.'
image: https://alternomy.com/opengraph-image-35z9bs?73aa05ffbdcd6fc9
layout: provider
mcp_servers:
- description: Remote MCP server at alternomy.com; 12 tools listed.
  name: Alternomy MCP server (com.alternomy/calculators)
  slug: alternomy-mcp-server-com-alternomy-calculators
modified: '2026-12-19'
name: Alternomy
nav: Providers
network: true
overview: Alternomy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Calculator, Consumer, Decision-Making, and Personal Finance.
random_paper: 31
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alternomy-com/alternomy-com-2026-12-08T192032.png
security:
- kind: domain-security
  name: Alternomy Domain Security
  slug: alternomy-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alternomy-com
tags:
- Finance
- Calculator
- Consumer
- Decision-Making
- Personal Finance
- Software-as-a-Service
website: https://alternomy.com/
---
