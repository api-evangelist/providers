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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Plain REST API under https://haystackeditor.com/v1 that the haystack CLI uses, with the repository in the path - create and read checks of a captured change, record verdicts on findings, upload patche
  name: Haystack HTTP API
  slug: haystack-http-api
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/haystack-sh/plans/haystack-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haystack-sh-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/haystack-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/haystack-sh/cli/haystack-sh-cli.yml
  title: ''
  type: CLI
  url: cli/haystack-sh-cli.yml
- group: operate
  href: https://artifacts.apis.io/haystack-sh/changelog/haystack-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/haystack-sh-changelog.yml
- group: design
  href: https://artifacts.apis.io/haystack-sh/conventions/haystack-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/haystack-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/haystack-sh/conventions/haystack-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haystack-sh-conventions.yml
- group: auth
  href: https://artifacts.apis.io/haystack-sh/authentication/haystack-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haystack-sh-authentication.yml
- group: operate
  href: https://artifacts.apis.io/haystack-sh/lifecycle/haystack-sh-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/haystack-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haystack-sh/lifecycle/haystack-sh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/haystack-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haystack-sh/errors/haystack-sh-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/haystack-sh-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/haystack-sh/llms/haystack-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haystack-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/haystack-sh/mcp/haystack-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/haystack-sh-mcp.yml
- group: other
  href: https://artifacts.apis.io/haystack-sh/hosts/haystack-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haystack-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/haystack-sh/integrations/haystack-sh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/haystack-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/haystack-sh/vendors/haystack-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haystack-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/haystack-sh/packages/haystack-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/haystack-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/haystack-sh/packages/haystack-sh-packages.yml
  title: ''
  type: Packages
  url: packages/haystack-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/haystack-sh/security/haystack-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haystack-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haystack.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://haystack.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://haystack.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://haystack.sh/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://haystack.sh/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haystack.sh/privacy
- group: operate
  title: ''
  type: Support
  url: https://haystack.sh/enterprise-contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haystackeditor
- group: company
  title: ''
  type: Twitter
  url: https://x.com/haystackreview
created: '2026-12-16'
description: Haystack (haystack.sh) is a Y Combinator-backed developer tool that gives coding agents hundreds of copies of an application, each set up like one of the team's real customers, so an agent can run its change with and without the edit, explore screens, APIs and database writes it can reach, and see what broke. It ships as the haystack CLI (npm @haystackeditor/cli) with a verify workflow, runs, and an agent setup skill, and is sold per team.
image: https://haystack.sh/brand/og-card.png
json_schemas:
- name: Haystack hosted case batch (CASE-BATCH-V1)
  property_count: 46
  slug: haystack-sh-case-batch.v1
- name: Haystack hosted Cloud Verifier result
  property_count: 23
  slug: haystack-sh-cloud-verifier.v1
- name: Generic --json error envelope
  property_count: 3
  slug: haystack-sh-error.v1
- name: 'Haystack feedback: a message sent to the Haystack team'
  property_count: 2
  slug: haystack-sh-feedback.v1
- name: 'Haystack init: this repository''s setup for `haystack verify`'
  property_count: 9
  slug: haystack-sh-init.v1
- name: 'Haystack init: this repository''s setup for `haystack verify`'
  property_count: 13
  slug: haystack-sh-init.v2
- name: 'Haystack login: a GitHub device-flow sign-in'
  property_count: 6
  slug: haystack-sh-login.v1
- name: Coding-agent setup review evidence
  property_count: 8
  slug: haystack-sh-onboarding-agent-review.v1
- name: 'Haystack verify answer: the repository''s onboarding facts after an answer'
  property_count: 2
  slug: haystack-sh-verify-answer.v1
- name: haystack verify flow --json
  property_count: 3
  slug: haystack-sh-verify-flow.v1
- name: 'Haystack verify onboarding: the onboarding of this checkout''s base'
  property_count: 2
  slug: haystack-sh-verify-onboarding.v1
- name: 'Haystack verify --raw: the service''s whole crawl record (CRAWL-V1)'
  property_count: 5
  slug: haystack-sh-verify-raw.v1
- name: haystack verify verdict --json
  property_count: 2
  slug: haystack-sh-verify-verdict.v1
- name: 'Haystack verify: the crawl of the current change (CRAWL-V1)'
  property_count: 4
  slug: haystack-sh-verify.v1
- name: 'Haystack verify: the report on the current change'
  property_count: 5
  slug: haystack-sh-verify.v2
layout: provider
mcp_servers:
- description: Haystack documents a stdio MCP server built into its haystack CLI (npm @haystackeditor/cli), started with `haystack verify hosted mcp`, for hosted verification runs of pushed commits. The docs state n
  name: Haystack MCP server (haystack CLI)
  slug: haystack-mcp-server-haystack-cli
modified: '2026-12-16'
name: Haystack
nav: Providers
network: true
overview: 'Haystack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, AI Agents, Coding Agents, and Testing.


  Haystack''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 20 more developer resources.'
plans:
- name: Haystack Plans Pricing
  plan_count: 2
  slug: haystack-sh-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Haystack Rate Limits
  slug: haystack-sh-rate-limits
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 60.5
    discoverability: 71.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Haystack Authentication
  slug: haystack-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Haystack Domain Security
  slug: haystack-sh-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: set-up-haystack
  slug: haystack-sh-set-up-haystack
  url: https://artifacts.apis.io/haystack-sh/skills/haystack-sh-set-up-haystack.md
slug: haystack-sh
tags:
- Company
- Developer Tools
- AI Agents
- Coding Agents
- Testing
- Verification
- CLI
website: https://haystack.sh/
---
