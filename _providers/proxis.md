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
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/proxis/integrations/proxis-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proxis-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/proxis/plans/proxis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxis-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/proxis/hosts/proxis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proxis-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxis/vendors/proxis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proxis-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.proxis.ai/
- group: auth
  href: https://artifacts.apis.io/proxis/security/proxis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxis-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.proxis.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.proxis.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.proxis.ai/auth/sign-in
- group: operate
  title: ''
  type: Contact
  url: https://www.proxis.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proxis-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/proxis_ai
coverage:
  checked: '2026-12-23'
  detail: Proxis's site (home, contact, an unlinked pricing page and sign-up) publishes no docs host, API reference, llms.txt or contract; the pricing page's 'Read Docs' control is a button with no link, and app.proxis.ai is a sign-in shell.
  evidence:
  - status: 200
    url: https://www.proxis.ai/
  - status: 404
    url: https://www.proxis.ai/docs
  - status: 404
    url: https://www.proxis.ai/llms.txt
  - status: 404
    url: https://app.proxis.ai/openapi.json
  - status: 200
    url: https://www.proxis.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Proxis is a San Francisco company (Y Combinator-backed) that builds AI internal tools for enterprises: it implements AI across an organization, onboarding non-technical employees onto AI tools, managing Claude Skills, building private AI agents and connecting them to a company''s system of record with employee-level permissions. It also ships the consumer app Gabber and has announced automated QA testing. Its site publishes a sign-up flow and a web app login, but no public API documentation, OpenAPI contract or developer program.'
image: https://www.proxis.ai/banner.png
layout: provider
modified: '2026-12-23'
name: Proxis
nav: Providers
network: true
overview: 'Proxis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Internal Tools, and Automation.


  Proxis'' developer surface includes pricing, signup flow, and 10 more developer resources.'
plans:
- name: Proxis Plans Pricing
  plan_count: 3
  slug: proxis-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proxis Domain Security
  slug: proxis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proxis
tags:
- Company
- Artificial Intelligence
- AI Agents
- Internal Tools
- Automation
- Enterprise
website: https://www.proxis.ai/
---
