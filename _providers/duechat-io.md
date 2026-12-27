---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: documented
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
- group: commercial
  href: https://artifacts.apis.io/duechat-io/plans/duechat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duechat-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/duechat-io/llms/duechat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duechat-io-llms.txt
- group: other
  href: https://artifacts.apis.io/duechat-io/hosts/duechat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/duechat-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/duechat-io/security/duechat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duechat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duechat.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://duechat.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duechat.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://duechat.io/security
- group: other
  title: ''
  type: Subprocessors
  url: https://duechat.io/privacy
coverage:
  checked: '2026-12-25'
  detail: DueChat (Pika Care d.o.o.) runs a consumer-facing bank statement converter with no API docs or contract on duechat.io (robots.txt disallows /api/, /docs and /api return 404), and the remote MCP endpoint its io.duechat/duechat MCP Registry entry advertises at https://duechat.io/mcp returns 404.
  evidence:
  - status: 200
    url: https://duechat.io/
  - status: 200
    url: https://duechat.io/llms.txt
  - status: 404
    url: https://duechat.io/mcp
  - status: 404
    url: https://duechat.io/docs
  - status: 404
    url: https://duechat.io/api
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: DueChat is a small web app for bookkeepers and small business owners, a brand of Pika Care d.o.o. (Slovenia). It converts bank statement PDFs and photos to CSV/XLSX with an automatic opening-to-closing balance check, keeps US and UK date formats as printed, auto-deletes uploads within an hour, and sells an Auto-Collect subscription that sends clients private monthly upload links. DueChat publishes no public API; an MCP server for invoice chasing listed in the official MCP Registry under io.duechat/duechat answered 404 when probed.
image: https://duechat.io/og.jpg
layout: provider
modified: '2026-12-25'
name: DueChat
nav: Providers
network: true
overview: 'DueChat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bookkeeping, Bank Statements, Document Conversion, and Accounting.


  DueChat''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: DueChat Plans Pricing
  plan_count: 2
  slug: duechat-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: DueChat Rate Limits
  slug: duechat-io-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 20.4
      score: 11.4
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DueChat Domain Security
  slug: duechat-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: duechat-io
tags:
- Company
- Bookkeeping
- Bank Statements
- Document Conversion
- Accounting
- Small Business
- MCP
website: https://duechat.io/
---
