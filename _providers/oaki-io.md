---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free remote MCP connector for ChatGPT, Claude and other MCP assistants (no sign-in). Share a resume and it returns live job openings from Oaki's index of jobs posted on company career sites, each with
  name: Oaki AI MCP Connector
  slug: oaki-ai-mcp-connector
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/oaki-io/rate-limits/oaki-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oaki-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oaki-io/plans/oaki-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oaki-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/oaki-io/authentication/oaki-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oaki-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/oaki-io/conformance/oaki-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oaki-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oaki-io/llms/oaki-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oaki-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/oaki-io/mcp/oaki-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oaki-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oaki-io/well-known/oaki-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oaki-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oaki-io/hosts/oaki-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oaki-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/oaki-io/integrations/oaki-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oaki-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oaki-io/vendors/oaki-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oaki-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oaki-io/security/oaki-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oaki-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oaki.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.oaki.io/assistants
- group: company
  title: ''
  type: Blog
  url: https://www.oaki.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oaki.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.oaki.io/
- group: company
  title: ''
  type: About
  url: https://www.oaki.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oaki.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oaki.io/legal/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.oaki.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oaki
- group: operate
  title: ''
  type: Support
  url: mailto:hello@oaki.io
created: '2026-12-25'
description: Oaki AI (Oaki Inc., based in Calabasas, CA and Vancouver, BC) is an AI job search tool. It finds jobs that match a user's preferences, tailors an ATS-optimized resume and cover letter for each application, and can apply on the user's behalf. It also offers a Chrome extension for one-click applying, interview preparation and an AI career assistant. A free remote MCP connector at https://www.oaki.io/mcp lets ChatGPT, Claude and other MCP assistants search live job openings and return fit scores and apply links.
image: https://www.oaki.io/images/og/oaki-default.png
json_schemas:
- name: find_jobs_for_resume input
  property_count: 4
  slug: oaki-io-find-jobs-for-resume-input
layout: provider
mcp_servers:
- description: 'Free remote MCP connector (no sign-in) that matches a pasted resume to live job postings from Oaki''s index of jobs on company career sites, returning up to 10 jobs with a fit score, a one-line reason '
  name: Oaki AI MCP Connector
  slug: oaki
modified: '2026-12-25'
name: Oaki AI
nav: Providers
network: true
overview: 'Oaki AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Job Search, Recruiting, and Resume.


  Oaki AI''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Oaki AI Plans Pricing
  plan_count: 7
  slug: oaki-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Oaki AI Rate Limits
  slug: oaki-io-rate-limits
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 33.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.4
    catalog_earned_first_party: 20.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Oaki AI Authentication
  slug: oaki-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oaki AI Domain Security
  slug: oaki-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oaki-io
tags:
- Company
- Artificial Intelligence
- Job Search
- Recruiting
- Resume
- Careers
- MCP
website: https://www.oaki.io/
---
