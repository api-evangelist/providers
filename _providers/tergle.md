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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tergle/hosts/tergle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tergle-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://tergle.com
- group: start
  title: ''
  type: Login
  url: https://app.tergle.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tergleai
- group: other
  title: ''
  type: X
  url: https://x.com/TergleAI
- group: auth
  href: https://artifacts.apis.io/tergle/security/tergle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tergle-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: tergle.com is a single-page Framer marketing site whose only call to action is a Calendly demo booking, its sitemap lists only the homepage, app.tergle.com redirects to a customer login, and no docs, OpenAPI, GraphQL, MCP, llms.txt or package exists on any of its hosts.
  evidence:
  - status: 200
    url: https://tergle.com
  - status: 200
    url: https://tergle.com/sitemap.xml
  - status: 200
    url: https://app.tergle.com/
  - status: 404
    url: https://tergle.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Tergle builds AI agents for auditors, automating repetitive internal and external audit work such as manual data manipulation, document processing and verification, with agents that analyze pages of data and surface discrepancies. A Y Combinator Winter 2025 company based in New York City, it delivers custom solutions through white-glove onboarding, workflow tailoring by engineers and experienced auditors, and year-round Slack and Zoom support. It publishes no public developer API; its product is a customer web application.
image: https://framerusercontent.com/images/Q2c6X9w8DPLbi1MeCooSbbJIe0.png
layout: provider
modified: '2026-12-24'
name: Tergle
nav: Providers
network: true
overview: Tergle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Audit, and Accounting.
random_paper: 3
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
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
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tergle Domain Security
  slug: tergle-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tergle
tags:
- Company
- Artificial Intelligence
- AI Agents
- Audit
- Accounting
- Compliance
- Automation
website: https://tergle.com
---
