---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.knowledge-raven.com/quickstart
- group: commercial
  href: https://artifacts.apis.io/knowledge-raven-com/plans/knowledge-raven-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knowledge-raven-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/knowledge-raven-com/authentication/knowledge-raven-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knowledge-raven-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/knowledge-raven-com/hosts/knowledge-raven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowledge-raven-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowledge-raven-com/vendors/knowledge-raven-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowledge-raven-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://knowledge-raven.com/login
- group: auth
  href: https://artifacts.apis.io/knowledge-raven-com/security/knowledge-raven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowledge-raven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowledge-raven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.knowledge-raven.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://knowledge-raven.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://knowledge-raven.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowledge-raven.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowledge-raven.com/privacy
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.knowledge-raven.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Knowledge Raven provides an AI‑powered knowledge base for teams, aggregating documents from sources like Confluence, Notion, Google Drive and GitHub. It enables AI agents such as Claude, ChatGPT, and Gemini to search across all connected content with citations, access controls, and usage insights. The platform offers a free starter tier and paid plans for teams, emphasizing data security and model‑agnostic integration via the Model Context Protocol (MCP).
image: https://knowledge-raven.com/opengraph-image
layout: provider
modified: '2026-11-13'
name: Knowledge Raven
nav: Providers
network: true
overview: 'Knowledge Raven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Base, Team Collaboration, Software-as-a-Service, and MCP.


  Knowledge Raven''s developer surface includes getting-started guide, authentication, documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Knowledge Raven Plans Pricing
  plan_count: 3
  slug: knowledge-raven-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Knowledge Raven Authentication
  slug: knowledge-raven-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Knowledge Raven Domain Security
  slug: knowledge-raven-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: knowledge-raven-com
tags:
- Artificial Intelligence
- Knowledge Base
- Team Collaboration
- Software-as-a-Service
- MCP
- Company
website: https://knowledge-raven.com/
---
