---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for HenryKnows conversational assistant providing immigration guidance. Documentation is at the guides page.
  name: HenryKnows API
  slug: henryknows-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/henryknows-info/plans/henryknows-info-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/henryknows-info-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/henryknows-info/a2a/henryknows-info-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/henryknows-info-a2a.yml
- group: agent
  href: https://artifacts.apis.io/henryknows-info/mcp/henryknows-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/henryknows-info-mcp.yml
- group: other
  href: https://artifacts.apis.io/henryknows-info/hosts/henryknows-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/henryknows-info-hosts.yml
- group: other
  href: https://artifacts.apis.io/henryknows-info/vendors/henryknows-info-vendors.yml
  title: ''
  type: Vendors
  url: vendors/henryknows-info-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://henryknows.info/news/
- group: auth
  href: https://artifacts.apis.io/henryknows-info/security/henryknows-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/henryknows-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://henryknows.info/
- group: docs
  title: ''
  type: Documentation
  url: https://henryknows.info/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://henryknows.info/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://henryknows.info/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://henryknows.info/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://henryknows.info/contact/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://henryknows.info/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: AI assistant that answers F-1 and SEVIS regulatory questions for international students and advisors, with citations to the primary sources, plus daily news on OPT, CPT, SEVIS and the rules as they change. HenryKnows provides up-to-date guidance and a conversational interface to help advisors navigate complex immigration regulations, ensuring compliance and saving time for both students and institutions.
layout: provider
mcp_servers:
- description: Remote MCP server at henryknows.info.
  name: HenryKnows MCP Server
  slug: henryknows-info-mcp-yml
modified: '2026-11-11'
name: HenryKnows
nav: Providers
network: true
overview: 'HenryKnows is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, Immigration, and Student Advisor.


  HenryKnows'' developer surface includes documentation, pricing, and 11 more developer resources.'
plans:
- name: HenryKnows Plans Pricing
  plan_count: 1
  slug: henryknows-info-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/henryknows-info/henryknows-info-2026-12-08T214415.png
security:
- kind: domain-security
  name: HenryKnows Domain Security
  slug: henryknows-info-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: henryknows-info
tags:
- Company
- Artificial Intelligence
- Education
- Immigration
- Student Advisor
website: https://henryknows.info/
---
