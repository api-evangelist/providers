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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API platform for AI agents, documented at https://melaya.org/en/documentation
  name: Melaya API
  slug: melaya-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/melaya-org/plans/melaya-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/melaya-org-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/melaya-org/hosts/melaya-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/melaya-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/melaya-org/vendors/melaya-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/melaya-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://melaya.org/en/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://melaya.org/en/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://melaya.org/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://melaya.org/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/melaya-labs
- group: docs
  title: ''
  type: Documentation
  url: https://melaya.org/en/documentation
- group: company
  title: ''
  type: Blog
  url: https://melaya.org/en/blog
- group: auth
  href: https://artifacts.apis.io/melaya-org/security/melaya-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melaya-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://melaya.org/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/melaya-labs/melaya-mcp
coverage:
  checked: '2026-11-18'
  detail: Documentation page provides HTML only, no OpenAPI/AsyncAPI/GraphQL spec discovered.
  evidence:
  - status: 200
    url: https://melaya.org/en/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Melaya provides an AI‑driven platform that lets agents operate browsers, phones, desktops and business tools under controlled permissions. It offers a remote MCP server, a visual builder for multi‑agent crews, and integrations with major LLM providers. Users can create custom agents, enforce approvals, and replay runs for auditability, with plans ranging from free trials to enterprise deployments.
image: https://melaya.org/og-socials.png
layout: provider
modified: '2026-11-18'
name: Melaya
nav: Providers
network: true
overview: 'Melaya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Platform, Automation, and MCP.


  Melaya''s developer surface includes pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Melaya Plans Pricing
  plan_count: 8
  slug: melaya-org-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 21.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/melaya-org/melaya-org-2026-12-08T230655.png
security:
- kind: domain-security
  name: Melaya Domain Security
  slug: melaya-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: melaya-org
tags:
- Artificial Intelligence
- Agents
- Platform
- Automation
- MCP
website: https://melaya.org/
---
