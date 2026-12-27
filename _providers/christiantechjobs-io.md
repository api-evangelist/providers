---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A public, read-only Model Context Protocol server (streamable HTTP, no sign-in) that lets AI assistants search current Christian Tech Jobs listings by keyword, category, remote and location, fetch a s
  name: Christian Tech Jobs MCP Server
  slug: christian-tech-jobs-mcp-server
- description: An RSS 2.0 feed of current job postings on Christian Tech Jobs, each item carrying the job title, employer, location, tags and a link to the job page, intended for feed readers and syndication.
  name: Christian Tech Jobs RSS Job Feed
  slug: christian-tech-jobs-rss-job-feed
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/christiantechjobs-io/plans/christiantechjobs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/christiantechjobs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/christiantechjobs-io/conventions/christiantechjobs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/christiantechjobs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/christiantechjobs-io/authentication/christiantechjobs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/christiantechjobs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/christiantechjobs-io/conformance/christiantechjobs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/christiantechjobs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/christiantechjobs-io/llms/christiantechjobs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/christiantechjobs-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/christiantechjobs-io/mcp/christiantechjobs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/christiantechjobs-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/christiantechjobs-io/well-known/christiantechjobs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/christiantechjobs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/christiantechjobs-io/hosts/christiantechjobs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/christiantechjobs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/christiantechjobs-io/vendors/christiantechjobs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/christiantechjobs-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/christiantechjobs-io/security/christiantechjobs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/christiantechjobs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.christiantechjobs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.christiantechjobs.io/ai-connector
- group: company
  title: ''
  type: Blog
  url: https://www.christiantechjobs.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.christiantechjobs.io/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.christiantechjobs.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.christiantechjobs.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.christiantechjobs.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.christiantechjobs.io/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.christiantechjobs.io/refund-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ctj_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/christiantechjobs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.christiantechjobs.io/privacy-policy
created: '2026-12-24'
description: Christian Tech Jobs is a job board for tech, design, marketing, communications and sales roles at Christian companies, churches and nonprofits, founded in 2023. Employers pay to post 30-day job listings and search a talent network, seekers can subscribe to a premium feed of roles gathered from Christian organizations' career pages, and a public, no-sign-in MCP server lets AI assistants such as Claude and ChatGPT search current listings, read individual jobs and list job categories. Sister boards are Christian Jobs List and Faith Friendly Jobs.
image: https://www.christiantechjobs.io/api/home-og
layout: provider
mcp_servers:
- description: Remote MCP server at www.christiantechjobs.io over streamable HTTP; 3 tools listed.
  name: Christian Tech Jobs MCP Server
  slug: io-christiantechjobs-jobs
modified: '2026-12-24'
name: Christian Tech Jobs
nav: Providers
network: true
overview: 'Christian Tech Jobs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Job Board, Recruiting, and Hiring.


  Christian Tech Jobs'' developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Christian Tech Jobs Plans Pricing
  plan_count: 7
  slug: christiantechjobs-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Christian Tech Jobs Rate Limits
  slug: christiantechjobs-io-rate-limits
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 27.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 86.7
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Christian Tech Jobs Authentication
  slug: christiantechjobs-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Christian Tech Jobs Domain Security
  slug: christiantechjobs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: christiantechjobs-io
tags:
- Company
- Job
- Job Board
- Recruiting
- Hiring
- Christian
- Non-Profit
- MCP
website: https://www.christiantechjobs.io/
---
