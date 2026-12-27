---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) for the EMOS executive job-search program. It exposes read-only advisory tools that explain what Executive Momentum OS is and its four areas, ret
  name: EMOS Advisor MCP Server
  slug: emos-advisor-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/momentumos-io/plans/momentumos-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momentumos-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/momentumos-io/conventions/momentumos-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/momentumos-io-conventions.yml
- group: other
  href: https://artifacts.apis.io/momentumos-io/hosts/momentumos-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/momentumos-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/momentumos-io/vendors/momentumos-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/momentumos-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://momentumos.io/
- group: auth
  href: https://artifacts.apis.io/momentumos-io/security/momentumos-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momentumos-io-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://executivemomentumos.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://executivemomentumos.com/resources/blog
- group: operate
  title: ''
  type: Contact
  url: https://executivemomentumos.com/contact
- group: start
  title: ''
  type: Login
  url: https://myemos.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momentumos.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://momentumos.io/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/momentumos
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://momentumos.io/privacy-policy
created: '2026-12-25'
description: 'MomentumOS is an AI-powered leadership platform that unifies executive outplacement and leadership development in two systems: EMOS (Executive Momentum OS), a structured executive job-search and career-transition program for senior Directors, VPs and C-suite leaders, and LDOS (Leadership Development OS) for organizations building and certifying leaders. Its machine surface is the EMOS Advisor, a free, anonymous remote MCP server published in the official MCP registry that answers questions about how EMOS works and where to start.'
image: https://storage.googleapis.com/gpt-engineer-file-uploads/0dqbij0FeMMvmAA64H2G5Fyeeak1/social-images/social-1762143430846-Social%20Share%20Box.png
layout: provider
mcp_servers:
- description: Remote MCP server at advisor.momentumos.io over streamable HTTP; 3 tools listed.
  name: MomentumOS MCP Server
  slug: emos-advisor
modified: '2026-12-25'
name: MomentumOS
nav: Providers
network: true
overview: 'MomentumOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Executive Search, Career Transition, and Leadership Development.


  MomentumOS''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: MomentumOS Plans Pricing
  plan_count: 2
  slug: momentumos-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: MomentumOS Rate Limits
  slug: momentumos-io-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MomentumOS Domain Security
  slug: momentumos-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: momentumos-io
tags:
- Company
- MCP
- Executive Search
- Career Transition
- Leadership Development
- Outplacement
- Artificial Intelligence
website: https://momentumos.io/
---
