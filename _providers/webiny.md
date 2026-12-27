---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Webiny Headless CMS exposes three separate GraphQL APIs on each self-hosted deployment -- the Read API (published content, /cms/read), the Preview API (draft and published content, /cms/preview) and t
  name: Webiny Headless CMS GraphQL API
  slug: webiny-headless-cms-graphql-api
- description: Webiny API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Webiny API
  slug: webiny-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/webiny/plans/webiny-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webiny-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webiny/rules/webiny-rules.yml
  title: ''
  type: Spectral
  url: rules/webiny-rules.yml
- group: design
  href: https://artifacts.apis.io/webiny/vocabulary/webiny-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webiny-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/webiny/cli/webiny-cli.yml
  title: ''
  type: CLI
  url: cli/webiny-cli.yml
- group: operate
  href: https://artifacts.apis.io/webiny/changelog/webiny-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webiny-changelog.yml
- group: design
  href: https://artifacts.apis.io/webiny/conventions/webiny-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webiny-conventions.yml
- group: auth
  href: https://artifacts.apis.io/webiny/authentication/webiny-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webiny-authentication.yml
- group: design
  href: https://artifacts.apis.io/webiny/lifecycle/webiny-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webiny-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webiny/conformance/webiny-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webiny-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webiny/mcp/webiny-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webiny-mcp.yml
- group: other
  href: https://artifacts.apis.io/webiny/hosts/webiny-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/webiny-hosts.yml
- group: other
  href: https://artifacts.apis.io/webiny/vendors/webiny-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/webiny-vendors.yml
- group: build
  href: https://artifacts.apis.io/webiny/packages/webiny-packages.yml
  title: ''
  type: SDKs
  url: packages/webiny-packages.yml
- group: build
  href: https://artifacts.apis.io/webiny/packages/webiny-packages.yml
  title: ''
  type: Packages
  url: packages/webiny-packages.yml
- group: auth
  href: https://artifacts.apis.io/webiny/security/webiny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webiny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.webiny.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.webiny.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.webiny.com/docs/get-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.webiny.com/docs/release-notes/upgrade-webiny
- group: company
  title: ''
  type: Blog
  url: https://www.webiny.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.webiny.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webiny
- group: operate
  title: ''
  type: Support
  url: https://www.webiny.com/forms/talk-to-us
- group: operate
  title: ''
  type: Community
  url: https://www.webiny.com/slack
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webiny.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webiny.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webiny
- group: other
  title: ''
  type: X
  url: https://x.com/WebinyCMS
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/webiny
created: '2026-12-24'
description: Webiny (Webiny Inc.) is an open-source, self-hosted headless CMS platform built for enterprise scale and positioned as an AI-programmable CMS. It runs serverless on the customer's own AWS cloud and offers multi-tenancy through a tenant manager, a headless CMS with a GraphQL content API, a website builder, a file manager, form building and publishing workflows. Teams can customize and extend it in code and keep full control of their content infrastructure.
image: https://www.webiny.com/social/webiny-og-cover.png
layout: provider
mcp_servers:
- description: Webiny publishes two MCP servers. (1) A remote documentation MCP server at https://mcp.docs.webiny.com/mcp, meant for clients that are not project-based IDEs (Claude Desktop, ChatGPT, Claude.ai), whic
  name: Webiny MCP Servers
  slug: webiny-mcp-servers
modified: '2026-12-24'
name: Webiny
nav: Providers
network: true
overview: 'Webiny is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Headless CMS, Content Management, Open Source, and Serverless.


  The Webiny catalog on APIs.io includes 1 Spectral governance ruleset.


  Webiny''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Webiny Plans Pricing
  plan_count: 5
  slug: webiny-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Webiny Rate Limits
  slug: webiny-rate-limits
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Webiny API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: webiny-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 35.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.89
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.1
    developer_ergonomics: 55.8
    discoverability: 60.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Webiny Authentication
  slug: webiny-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Webiny Domain Security
  slug: webiny-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webiny
tags:
- Company
- Headless CMS
- Content Management
- Open Source
- Serverless
- GraphQL
- Multi-Tenancy
- Amazon Web Services
website: https://www.webiny.com/
---
