---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Satelo provides a platform for site promotion but does not expose a public machine‑readable API specification. Documentation is available at the Guides page.
  name: Satelo API
  slug: satelo-api
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://satelo.io/guides/
- group: commercial
  href: https://artifacts.apis.io/satelo-io/plans/satelo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/satelo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/satelo-io/llms/satelo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satelo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/satelo-io/mcp/satelo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/satelo-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/satelo-io/hosts/satelo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satelo-io-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://satelo.io/pricing/
- group: auth
  href: https://artifacts.apis.io/satelo-io/security/satelo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satelo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satelo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://satelo.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://satelo.io/how-it-works/
- group: company
  title: ''
  type: Blog
  url: https://satelo.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satelo.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satelo.io/privacy.html
created: '2026-11-23'
description: Satelo is a platform that helps small and mid-size websites increase their visibility through a network of partner article exchanges. Websites of similar niche and quality score publish articles about each other, earning credits and satellites that can be spent on further promotions. The service includes a free site checker, WordPress plugin, and an MCP server, emphasizing honest quality scores and transparent pricing while avoiding link schemes that manipulate search rankings.
image: https://satelo.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at satelo.io requiring an API key.
  name: Satelo MCP Server
  slug: satelo-io-mcp-yml
modified: '2026-11-23'
name: Satelo
nav: Providers
network: true
overview: 'Satelo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Link Exchange, Content Marketing, and Small Business.


  Satelo''s developer surface includes documentation, pricing, API reference, getting-started guide, engineering blog, and 8 more developer resources.'
plans:
- name: Satelo Plans Pricing
  plan_count: 3
  slug: satelo-io-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Satelo Domain Security
  slug: satelo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: satelo-io
tags:
- Company
- SEO
- Link Exchange
- Content Marketing
- Small Business
website: https://satelo.io/
---
