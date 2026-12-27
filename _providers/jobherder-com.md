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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/jobherder-com/plans/jobherder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobherder-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jobherder-com/llms/jobherder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobherder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jobherder-com/a2a/jobherder-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobherder-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jobherder-com/mcp/jobherder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobherder-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobherder-com/well-known/jobherder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobherder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobherder-com/hosts/jobherder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobherder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobherder-com/vendors/jobherder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobherder-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://jobherder.com/help
- group: start
  title: ''
  type: Login
  url: https://jobherder.com/sign-in
- group: auth
  href: https://artifacts.apis.io/jobherder-com/security/jobherder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobherder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobherder.com/
- group: company
  title: ''
  type: Blog
  url: https://jobherder.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jobherder.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobherder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobherder.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://jobherder.com/auth.md
created: '2026-11-12'
description: Jobherder is a job‑search automation service that lets users upload a CV and receive a curated set of seven job applications, each with a tailored CV and cover letter. The platform searches across job boards, company career systems, and the wider web, applying AI‑driven ranking and filtering while stripping personal identifiers before search. Users pay per search, with pricing plans starting at €9.99 for a single search. The service emphasizes privacy, ensuring personal data is not sent to language models and is only re‑attached after document generation. Jobherder aims to streamline the application process, reduce bias, and save time for job seekers.
image: https://jobherder.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at jobherder.com.
  name: Jobherder MCP Server
  slug: jobherder-com-mcp-yml
modified: '2026-11-12'
name: Jobherder
nav: Providers
network: true
overview: 'Jobherder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Artificial Intelligence, Automation, Privacy, and Careers.


  Jobherder''s developer surface includes support, engineering blog, pricing, documentation, and 12 more developer resources.'
plans:
- name: Jobherder Plans Pricing
  plan_count: 3
  slug: jobherder-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobherder-com/jobherder-com-2026-12-08T221916.png
security:
- kind: domain-security
  name: Jobherder Domain Security
  slug: jobherder-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jobherder-com
tags:
- Job Search
- Artificial Intelligence
- Automation
- Privacy
- Careers
website: https://jobherder.com/
---
