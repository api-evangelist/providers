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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/titanio/llms/titanio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/titanio-llms.txt
- group: agent
  href: https://artifacts.apis.io/titanio/well-known/titanio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/titanio-well-known.yml
- group: other
  href: https://artifacts.apis.io/titanio/hosts/titanio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/titanio-hosts.yml
- group: build
  href: https://artifacts.apis.io/titanio/integrations/titanio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/titanio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/titanio/vendors/titanio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/titanio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/titanio/security/titanio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titanio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.titanio.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.titanio.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://titanio.ai/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.titanio.ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.titanio.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: Titanio's site, llms.txt and sitemap describe an ERP-connected AI sales product sold by demo with no developer docs, API reference or published contract; the only machine surface is an undocumented app backend at api.titanio.ai whose RFC 9728 protected-resource document points at auth.titanio.ai with OpenID scopes only.
  evidence:
  - status: 200
    url: https://www.titanio.ai/
  - status: 200
    url: https://www.titanio.ai/llms.txt
  - status: 200
    url: https://www.titanio.ai/sitemap.xml
  - status: 404
    url: https://www.titanio.ai/pricing
  - status: 200
    url: https://api.titanio.ai/.well-known/oauth-protected-resource
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Titanio is an AI sales system for distributors and wholesalers, operated by AI Founders, Inc., a Delaware corporation backed by Y Combinator. It runs on the distributor''s existing ERP (Epicor, SAP, Microsoft Dynamics, NetSuite, Infor) and offers three products: AI Field Sales (route planning, visit briefs, automatic visit reports and follow-ups), AI Contact Center (calls, texts, email and WhatsApp answered by AI, with quoting and order entry into the ERP) and AI Commerce (a branded ordering app, conversational ordering and reactivation of lapsed accounts). Titanio does not publish a public API or developer documentation.'
image: https://titanio.ai/assets/og/default.png
layout: provider
modified: '2026-12-24'
name: Titanio
nav: Providers
network: true
overview: 'Titanio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Distribution, and Wholesale.


  Titanio''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Titanio Plans Pricing
  plan_count: 0
  slug: titanio-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Titanio Rate Limits
  slug: titanio-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 8.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Titanio Domain Security
  slug: titanio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: titanio
tags:
- Company
- Artificial Intelligence
- Sales
- Distribution
- Wholesale
- CRM
- ERP Integration
- Contact Center
website: https://www.titanio.ai/
---
