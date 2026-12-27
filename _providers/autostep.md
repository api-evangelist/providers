---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/autostep/llms/autostep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autostep-llms.txt
- group: other
  href: https://artifacts.apis.io/autostep/hosts/autostep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autostep-hosts.yml
- group: other
  href: https://artifacts.apis.io/autostep/vendors/autostep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autostep-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autostep/security/autostep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autostep-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autostep/security/autostep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autostep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autostep.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.autostep.ai/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://autostep.ai/blogs/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autostep.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.autostep.ai/
coverage:
  checked: '2026-12-09'
  detail: 'Autostep sells a desktop-installed process-discovery product through demos: its site (sitemap lists only /, /privacy, /blogs) and its llms.txt name no API, docs or developer host, the ''Pricing'' link is a Calendly booking, api.autostep.ai and docs.autostep.ai do not resolve, and the github.com/autostep org belongs to an unrelated AutoStep BDD testing framework.'
  evidence:
  - status: 200
    url: https://www.autostep.ai/
  - status: 200
    url: https://www.autostep.ai/llms.txt
  - status: 200
    url: https://www.autostep.ai/sitemap.xml
  - status: 200
    url: https://dashboard.autostep.ai/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Autostep (operated by Accrued, Inc., backed by Y Combinator and Neo) is an operational-intelligence product that is installed on employee desktops to observe how work happens, surface every repetitive process by department, role and task, price each one in real dollars, and then recommend or build the right AI agent or process change. It also keeps a queryable record of how the company works (context mining). It publishes no public API, developer documentation or SDK; access is sold through demos.
image: https://autostep.ai/images/og-preview.png
layout: provider
modified: '2026-12-09'
name: Autostep
nav: Providers
network: true
overview: 'Autostep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Process Mining, Operational Intelligence, Artificial Intelligence, and AI Agents.


  Autostep''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Autostep Plans Pricing
  plan_count: 0
  slug: autostep-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Autostep Domain Security
  slug: autostep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Autostep Trust Center
  slug: autostep-trust-center
  summary_line: trust center published
slug: autostep
tags:
- Company
- Process Mining
- Operational Intelligence
- Artificial Intelligence
- AI Agents
- Automation
- Productivity
website: https://autostep.ai/
---
