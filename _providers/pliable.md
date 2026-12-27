---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Pliable AI Connect is a governed MCP connector: Pliable builds and maintains the connections to a customer''s systems (modern APIs, databases, on-prem systems, spreadsheets) into one governed data laye'
  name: Pliable AI Connect (MCP)
  slug: pliable-ai-connect
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pliable/plans/pliable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pliable-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pliable/well-known/pliable-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pliable-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/pliable/well-known/pliable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pliable-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pliable/security/pliable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pliable-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/pliable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pliable/hosts/pliable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pliable-hosts.yml
- group: other
  href: https://artifacts.apis.io/pliable/vendors/pliable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pliable-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pliable/security/pliable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pliable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pliable.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pliable.co/
- group: company
  title: ''
  type: Blog
  url: https://pliable.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://pliable.co/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://pliable.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pliable.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pliable.co/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.pliable.co
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pliable.co/
- group: operate
  title: ''
  type: Contact
  url: https://pliable.co/meeting
- group: company
  title: ''
  type: About
  url: https://pliable.co/about
- group: operate
  title: ''
  type: FAQ
  url: https://pliable.co/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gopliable/
- group: auth
  title: ''
  type: X-TrustCenterSite
  url: https://trust.pliable.co/
coverage:
  checked: '2026-12-24'
  detail: Pliable documents its AI Connect MCP connector only as client-rendered marketing copy on pliable.co/product/mcp naming no endpoint or tools, and docs.pliable.co is a Notion JavaScript page; no machine-readable contract is published on any of its hosts.
  evidence:
  - status: 200
    url: https://pliable.co/product/mcp
  - status: 200
    url: https://docs.pliable.co/
  - status: 404
    url: https://docs.pliable.co/llms.txt
  - status: 404
    url: https://pliable.co/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Pliable is a data and AI analytics company for middle-market businesses that describes itself as "the AI brain for your business" and "the first agentic data team for middle-market businesses". Its platform connects to the systems a company already runs (such as Salesforce, NetSuite, HubSpot and on-prem SQL), builds a governed data foundation that reflects how the business sees itself, and gives teams an AI analyst that answers questions in seconds without a dedicated data engineering team. Product areas include AI Connect with MCP access, embedded analytics, and AI readiness services.
image: https://pliable.co/pliable-card.png
layout: provider
modified: '2026-12-24'
name: Pliable
nav: Providers
network: true
overview: 'Pliable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Data Integration, and Business Intelligence.


  Pliable''s developer surface includes documentation, engineering blog, pricing, FAQ, and 18 more developer resources.'
plans:
- name: Pliable Plans Pricing
  plan_count: 1
  slug: pliable-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 23.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.8
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pliable Domain Security
  slug: pliable-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Pliable Trust Center
  slug: pliable-trust-center
  summary_line: trust center published
slug: pliable
tags:
- Company
- Artificial Intelligence
- Analytics
- Data Integration
- Business Intelligence
- Embedded Analytics
- MCP
website: https://pliable.co
---
