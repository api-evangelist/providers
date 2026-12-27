---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: API reference for LegalAIMCP directory of AI tools for law firms. Provides listings and MCP server information.
  name: LegalAIMCP Directory API
  slug: legalaimcp-directory-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/legalaimcp-com/plans/legalaimcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/legalaimcp-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/legalaimcp-com/llms/legalaimcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legalaimcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/legalaimcp-com/hosts/legalaimcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/legalaimcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/legalaimcp-com/vendors/legalaimcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/legalaimcp-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://legalaimcp.com/guides/connect-claude-to-clio
- group: auth
  href: https://artifacts.apis.io/legalaimcp-com/security/legalaimcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legalaimcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legalaimcp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://legalaimcp.com/servers
- group: start
  title: ''
  type: GettingStarted
  url: https://legalaimcp.com/workflow-plan
- group: company
  title: ''
  type: Blog
  url: https://legalaimcp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://legalaimcp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legalaimcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legalaimcp.com/privacy
coverage:
  checked: '2026-11-15'
  detail: The provider site provides only HTML pages without any OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://legalaimcp.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LegalAIMCP is a curated directory of AI integrations built specifically for the legal industry. It catalogs MCP servers that let AI assistants connect directly to the tools law firms use, bridging the gap between developers and lawyers. The platform provides workflow planning, tool submissions, and up-to-date listings, ensuring dead tools are removed automatically.
image: https://legalaimcp.com/opengraph-image?4b005ad8a756f689
layout: provider
modified: '2026-11-15'
name: LegalAIMCP
nav: Providers
network: true
overview: 'LegalAIMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Directory, MCP, and Law Firms.


  LegalAIMCP''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: LegalAIMCP Plans Pricing
  plan_count: 2
  slug: legalaimcp-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legalaimcp-com/legalaimcp-com-2026-12-08T224257.png
security:
- kind: domain-security
  name: LegalAIMCP Domain Security
  slug: legalaimcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: legalaimcp-com
tags:
- Legal Tech
- Artificial Intelligence
- Directory
- MCP
- Law Firms
website: https://legalaimcp.com/
---
