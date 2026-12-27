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
  href: https://artifacts.apis.io/tiny/hosts/tiny-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiny-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiny/vendors/tiny-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiny-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tiny/security/tiny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andtiny.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andtiny.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andtiny.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://andtiny.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/and-tiny
coverage:
  checked: '2026-12-24'
  detail: Tiny's andtiny.com is a JavaScript-rendered marketing page linking only to a log-in, privacy and terms page with a request-demo CTA; it publishes no docs, contract or SDK, and api.andtiny.com is only the private Convex backend of its own web app ("This Convex deployment is running").
  evidence:
  - status: 200
    url: https://andtiny.com
  - status: 200
    url: https://api.andtiny.com/
  - status: 200
    url: https://andtiny.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tiny (Tiny Tech Pte. Ltd., Singapore; Y Combinator Fall 2024) builds an agentic ERP system for factories, where AI agents automate repetitive sales, procurement and production workflows for manufacturers that still run on Excel and siloed unstructured data. The product is a login-only web application at andtiny.com sold through a request-a-demo flow; Tiny publishes no public API, developer documentation, SDK or MCP server.
image: https://bookface-images.s3.amazonaws.com/small_logos/bc7095317389a5c68c0c208c8ea8d41d1ba3ad7c.png
layout: provider
modified: '2026-12-24'
name: Tiny
nav: Providers
network: true
overview: Tiny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Manufacturing, Workflow Automation, and AI Agents.
random_paper: 12
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tiny Domain Security
  slug: tiny-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiny
tags:
- Company
- ERP
- Manufacturing
- Workflow Automation
- AI Agents
- B2B
- Software-as-a-Service
- Enterprise Software
website: https://andtiny.com
---
