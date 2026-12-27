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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/trebu/hosts/trebu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trebu-hosts.yml
- group: build
  href: https://artifacts.apis.io/trebu/integrations/trebu-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trebu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trebu/vendors/trebu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trebu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trebu/security/trebu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trebu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trebu.ai/
- group: company
  title: ''
  type: Blog
  url: https://trebu.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trebu.ai/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trebu.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trebu-tech/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trebu.ai/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: trebu.ai is a bilingual marketing site for WhatsApp/email logistics AI agents sold by demo request; its sitemap lists only home, blog, posts and legal pages, /docs /developers /api /pricing all 404, and no api/docs/developers subdomain resolves.
  evidence:
  - status: 200
    url: https://trebu.ai/
  - status: 200
    url: https://trebu.ai/sitemap.xml
  - status: 404
    url: https://trebu.ai/docs
  - status: 404
    url: https://trebu.ai/developers
  - status: 404
    url: https://trebu.ai/api
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Trebu (TB NETWORKS, S.A.P.I. de C.V., Mexico City) builds AI agents for logistics that work on top of WhatsApp and email: they request and capture carrier availability, turn customer and supplier messages into structured load and order data, and help shippers, 3PLs and carriers find, confirm and assign transport units, with a dashboard of assigned and pending loads. Trebu is backed by Y Combinator. It publishes no public API, developer documentation or SDK; access is sold through a demo request.'
layout: provider
modified: '2026-12-24'
name: Trebu
nav: Providers
network: true
overview: 'Trebu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Artificial Intelligence, and AI Agents.


  Trebu''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trebu Domain Security
  slug: trebu-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trebu
tags:
- Company
- Logistics
- Freight
- Artificial Intelligence
- AI Agents
- WhatsApp
- Transportation
- Mexico
website: https://www.trebu.ai/
---
