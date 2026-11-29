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
    agent_skills: unknown
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gscmate.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gscmate.com/privacy.html
- group: agent
  href: https://artifacts.apis.io/gscmate-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gscmate-com/llms/gscmate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gscmate-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gscmate-com/well-known/gscmate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gscmate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gscmate-com/hosts/gscmate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gscmate-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gscmate-com/security/gscmate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gscmate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gscmate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gscmate.com/#documentation
- group: docs
  title: ''
  type: APIReference
  url: https://gscmate.com/#api
- group: start
  title: ''
  type: GettingStarted
  url: https://gscmate.com/#how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://gscmate.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://gscmate.com/#support
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on api.gscmate.com or gscmate.com.
  evidence:
  - status: 404
    url: https://api.gscmate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GSCmate provides a secure, read‑only MCP server that connects Google Search Console data to AI agents such as ChatGPT, Claude, and Gemini. Users can query clicks, impressions, CTR, and position across queries, pages, devices, and dates, with integration guides for many popular AI tools. The service operates on a subscription model ($19/month) with a free trial of 50 calls, and emphasizes privacy by not storing data for model training.
image: https://gscmate.com/use-cases/portfolio-flow.webp
layout: provider
modified: '2026-11-10'
name: GSCmate
nav: Providers
network: true
overview: 'GSCmate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Search Console, MCP, and Data Integration.


  GSCmate''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 18.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.8
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GSCmate Domain Security
  slug: gscmate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gscmate-com
tags:
- Company
- Artificial Intelligence
- Search Console
- MCP
- Data Integration
- Subscription
website: https://gscmate.com/
---
