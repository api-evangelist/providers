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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kosts-io/plans/kosts-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kosts-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kosts-io/llms/kosts-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kosts-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kosts-io/mcp/kosts-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kosts-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kosts-io/well-known/kosts-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kosts-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kosts-io/hosts/kosts-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kosts-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kosts-io/vendors/kosts-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kosts-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kosts.io/en/terms
- group: auth
  title: ''
  type: Security
  url: https://kosts.io/en/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kosts.io/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://kosts.io/en/pricing
- group: other
  title: ''
  type: Leadership
  url: https://kosts.io/funktionen/team
- group: company
  title: ''
  type: Blog
  url: https://kosts.io/blog
- group: auth
  href: https://artifacts.apis.io/kosts-io/security/kosts-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kosts-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kosts.io/
coverage:
  checked: '2026-12-25'
  detail: Provider's openapi.json endpoint returns 404 page not found, and no documentation host is identified.
  evidence:
  - status: 404
    url: https://app.kosts.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Kosts provides a cloud-based solution for small businesses and freelancers to collect, digitize, and manage receipts and invoices. Using AI-powered OCR, the platform automatically extracts key fields from scanned documents, cleans data, and organizes it for easy export to accounting software or direct handover to tax advisors. Features include multi‑device syncing, role‑based access, secure German‑hosted storage, and integration with MCP‑servers like Claude, ChatGPT, and Grok. Kosts aims to simplify bookkeeping, reduce manual entry, and ensure compliance with GoBD standards.
image: https://kosts.io/_og/s/o_ld5evn.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.kosts.io.
  name: Kosts MCP Server
  slug: kosts-io-mcp-yml
modified: '2026-12-25'
name: Kosts
nav: Providers
network: true
overview: 'Kosts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, OCR, Software-as-a-Service, and German.


  Kosts'' developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Kosts Plans Pricing
  plan_count: 4
  slug: kosts-io-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kosts Domain Security
  slug: kosts-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kosts-io
tags:
- Company
- Accounting
- OCR
- Software-as-a-Service
- German
website: https://kosts.io/
---
