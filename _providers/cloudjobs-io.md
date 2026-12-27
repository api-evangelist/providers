---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public remote MCP server (streamable HTTP, stateless, no auth) that lets AI assistants search CloudJobs job listings, look up companies and salary benchmarks, read market reports and pull certificatio
  name: CloudJobs MCP Server
  slug: cloudjobs-mcp-server
- description: Open cloud/DevOps job-market datasets published as static CSV and JSON downloads (jobs, companies, certifications, locations, market overview) under CC BY 4.0.
  name: CloudJobs Open Datasets
  slug: cloudjobs-open-datasets
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/cloudjobs-io/rate-limits/cloudjobs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudjobs-io-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/cloudjobs-io/changelog/cloudjobs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudjobs-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudjobs-io/conventions/cloudjobs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudjobs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudjobs-io/authentication/cloudjobs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudjobs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudjobs-io/lifecycle/cloudjobs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudjobs-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cloudjobs-io/llms/cloudjobs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudjobs-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudjobs-io/mcp/cloudjobs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudjobs-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/cloudjobs-io/hosts/cloudjobs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudjobs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudjobs-io/vendors/cloudjobs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudjobs-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://cloudjobs.io/study/tech/security
- group: company
  title: ''
  type: Website
  url: https://cloudjobs.io/
- group: auth
  href: https://artifacts.apis.io/cloudjobs-io/security/cloudjobs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudjobs-io-domain-security.yml
- group: docs
  title: CloudJobs MCP Server
  type: Documentation
  url: https://cloudjobs.io/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cloudjobs.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://cloudjobs.io/insights
- group: operate
  title: ''
  type: Support
  url: https://cloudjobs.io/contact
- group: company
  title: ''
  type: About
  url: https://cloudjobs.io/about
- group: other
  title: ''
  type: Datasets
  url: https://cloudjobs.io/datasets
- group: start
  title: ''
  type: Login
  url: https://cloudjobs.io/auth/login?redirectTo=%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudjobs.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudjobs.io/privacy
created: '2026-12-24'
description: CloudJobs (cloudjobs.io) is a career platform for cloud engineers, DevOps practitioners and SREs, founded by John Mehler. It aggregates live cloud and DevOps job postings tagged with salary ranges, technologies and certifications, publishes company profiles with salary statistics, job-market insights and reports, certification practice tests and a resume builder, releases open job-market datasets as CSV/JSON under CC BY 4.0, and exposes a public, read-only, no-auth remote MCP server at https://cloudjobs.io/mcp for AI assistants.
image: https://cloudjobs.io/cloudjobs-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at cloudjobs.io; 12 tools listed.
  name: CloudJobs MCP Server
  slug: cloudjobs
modified: '2026-12-24'
name: CloudJobs
nav: Providers
network: true
overview: 'CloudJobs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Careers, Cloud Computing, and DevOps.


  CloudJobs'' developer surface includes changelog, authentication, documentation, engineering blog, support, and 16 more developer resources.'
plans:
- name: CloudJobs Plans Pricing
  plan_count: 0
  slug: cloudjobs-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: CloudJobs Rate Limits
  slug: cloudjobs-io-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    base: 23.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloudJobs Authentication
  slug: cloudjobs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CloudJobs Domain Security
  slug: cloudjobs-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudjobs-io
tags:
- Company
- Job
- Careers
- Cloud Computing
- DevOps
- Certification
- Salary Data
- Open Data
- MCP
website: https://cloudjobs.io/
---
