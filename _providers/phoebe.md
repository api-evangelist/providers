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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    mcp_server: platform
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/phoebe/plans/phoebe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phoebe-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://withcoral.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/phoebe/security/phoebe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phoebe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phoebe/security/phoebe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/phoebe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phoebe/security/phoebe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phoebe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withcoral.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://withcoral.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://withcoral.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://withcoral.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://withcoral.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://withcoral.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withcoral
- group: operate
  title: ''
  type: Support
  url: https://withcoral.com/discord
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withcoral.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withcoral.com/privacy
- group: agent
  href: https://artifacts.apis.io/phoebe/llms/phoebe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phoebe-llms.txt
- group: agent
  href: https://artifacts.apis.io/phoebe/well-known/phoebe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phoebe-well-known.yml
- group: auth
  href: https://artifacts.apis.io/phoebe/well-known/phoebe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phoebe-security.txt
- group: agent
  href: https://artifacts.apis.io/phoebe/mcp/phoebe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phoebe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/phoebe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/phoebe/packages/phoebe-packages.yml
  title: ''
  type: Packages
  url: packages/phoebe-packages.yml
- group: build
  href: https://artifacts.apis.io/phoebe/cli/phoebe-cli.yml
  title: ''
  type: CLI
  url: cli/phoebe-cli.yml
- group: operate
  href: https://artifacts.apis.io/phoebe/changelog/phoebe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phoebe-changelog.yml
- group: design
  href: https://artifacts.apis.io/phoebe/lifecycle/phoebe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phoebe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phoebe/conventions/phoebe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phoebe-conventions.yml
- group: design
  href: https://artifacts.apis.io/phoebe/conformance/phoebe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phoebe-conformance.yml
- group: auth
  href: https://artifacts.apis.io/phoebe/conformance/phoebe-conformance.yml
  title: ''
  type: Compliance
  url: conformance/phoebe-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/phoebe/terms/phoebe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phoebe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phoebe/privacy/phoebe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phoebe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phoebe/eligibility/phoebe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phoebe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/phoebe/data-license/phoebe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/phoebe-data-license.yml
created: '2026-07-17'
description: Coral is a local-first SQL runtime that gives AI agents governed, read-only access to data across any API, database, or file system using standard SQL — no custom integrations, ETL, or glue code required. Built by Phoebe Technology Limited (a GV / Google Ventures portfolio company incorporated in England and Wales, formerly branded Phoebe at phoebe.ai), Coral translates SQL into API calls or file reads and returns a single result set, handling authentication, authorization, pagination, rate limiting, and schema mapping automatically. It ships 25+ bundled sources (GitHub, GitLab, Slack, Datadog, Linear, Sentry, Jira, Stripe, PagerDuty, Notion, Grafana, Confluence and more), supports cross-source SQL JOINs executed locally, and exposes the same runtime over the Model Context Protocol (MCP) or a CLI. Coral is open-source (Apache-2.0), self-hosted so queries and data never leave your infrastructure, and ISO 27001:2022 certified / GDPR compliant.
image: https://withcoral.com/og-image.png
layout: provider
mcp_servers:
- description: 'Coral is itself an MCP server: the same local SQL runtime that the CLI drives is exposed to agents over MCP via `coral mcp-stdio`. A separate hosted MCP server (Mintlify) provides documentation search'
  name: Coral MCP Server
  slug: phoebe-mcp-yml
modified: '2026-10-06'
name: Coral
nav: Providers
network: true
overview: 'Coral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, MCP, and SQL.


  Coral''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, CLI, changelog, and 24 more developer resources.'
plans:
- name: Coral Plans Pricing
  plan_count: 3
  slug: phoebe-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 36.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 58.3
    operational_transparency: 28.6
  previous_composite: 38.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phoebe/phoebe-2026-09-02T151147.png
security:
- kind: domain-security
  name: Coral Domain Security
  slug: phoebe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coral Vulnerability Disclosure
  slug: phoebe-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Withcoral
  slug: phoebe-coral
  url: https://artifacts.apis.io/phoebe/skills/phoebe-coral.md
slug: phoebe
tags:
- Company
- Artificial Intelligence
- Agents
- MCP
- SQL
- Data Access
- Data Integration
- Developer Tools
- Open Source
website: https://withcoral.com
---
