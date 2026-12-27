---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.aviator.co
  baseurl_source: declared
  description: 'Aviator API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider''s own document. Covers the REST API at api.aviator.co/api/v1 (MergeQueue '
  name: Aviator API
  slug: aviator-api
- description: Aviator's GraphQL API for accessing pull request and other Aviator data, authenticated with a bearer API token from app.aviator.co settings. The docs name https://api.aviator.co/graphql (and https://a
  name: Aviator GraphQL API
  slug: aviator-graphql-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/aviator/plans/aviator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aviator-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aviator/rules/aviator-rules.yml
  title: ''
  type: Spectral
  url: rules/aviator-rules.yml
- group: design
  href: https://artifacts.apis.io/aviator/vocabulary/aviator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aviator-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aviator/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/aviator/cli/aviator-cli.yml
  title: ''
  type: CLI
  url: cli/aviator-cli.yml
- group: operate
  href: https://artifacts.apis.io/aviator/changelog/aviator-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aviator-changelog.yml
- group: design
  href: https://artifacts.apis.io/aviator/conventions/aviator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aviator-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.aviator.co/
- group: auth
  href: https://artifacts.apis.io/aviator/authentication/aviator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aviator-authentication.yml
- group: design
  href: https://artifacts.apis.io/aviator/lifecycle/aviator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aviator-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aviator/errors/aviator-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aviator-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aviator/conformance/aviator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aviator-conformance.yml
- group: other
  href: https://artifacts.apis.io/aviator/overlays/aviator-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aviator-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aviator/llms/aviator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviator-llms.txt
- group: build
  href: https://artifacts.apis.io/aviator/mcp/aviator-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aviator-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aviator/mcp/aviator-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aviator-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aviator/well-known/aviator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aviator-well-known.yml
- group: other
  href: https://artifacts.apis.io/aviator/hosts/aviator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aviator-hosts.yml
- group: build
  href: https://artifacts.apis.io/aviator/integrations/aviator-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aviator-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aviator/vendors/aviator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aviator-vendors.yml
- group: build
  href: https://artifacts.apis.io/aviator/packages/aviator-packages.yml
  title: ''
  type: SDKs
  url: packages/aviator-packages.yml
- group: build
  href: https://artifacts.apis.io/aviator/packages/aviator-packages.yml
  title: ''
  type: Packages
  url: packages/aviator-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aviator.co\
- group: auth
  href: https://artifacts.apis.io/aviator/security/aviator-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aviator-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aviator/security/aviator-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aviator-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aviator/security/aviator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aviator.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aviator.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aviator.co/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aviator.co/getting-started/mergequeue
- group: build
  title: ''
  type: CLI
  url: https://docs.aviator.co/aviator-cli
- group: operate
  title: ''
  type: FAQ
  url: https://docs.aviator.co/manage/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.aviator.co/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.aviator.co/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aviator.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aviator.co/
- group: auth
  title: ''
  type: Security
  url: https://www.aviator.co/security
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.aviator.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aviator-co
- group: start
  title: ''
  type: SignUp
  url: https://app.aviator.co/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aviator.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aviator.co/privacy
- group: company
  title: ''
  type: AboutUs
  url: https://www.aviator.co/about-us
- group: operate
  title: ''
  type: Discord
  url: https://www.aviator.co/discord
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aviator-co/
- group: other
  title: ''
  type: X
  url: https://x.com/aviator_co_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Aviator-Co
created: '2026-12-09'
description: Aviator (Aviator Inc.) is a Y Combinator-backed developer productivity company that helps engineering teams ship AI-generated code quickly and reliably. Its platform covers MergeQueue for automated, conflict-free merging, stacked pull requests with the av CLI, team code reviews, runbooks, deterministic verification and merge-to-deploy release automation, and it exposes REST, GraphQL and webhook APIs so teams can access and mutate Aviator resources programmatically.
image: https://www.aviator.co/logos/aviator-wordmark.svg
layout: provider
mcp_servers:
- description: Aviator advertises an MCP server for its documentation ("Agents can also search and read this documentation through its MCP server") at https://docs.aviator.co/~gitbook/mcp. It is a GitBook-hosted doc
  name: Aviator Documentation MCP Server
  slug: aviator-documentation-mcp-server
modified: '2026-12-09'
name: Aviator
nav: Providers
network: true
overview: 'Aviator is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Merge Queue, Code Review, and Continuous Integration.


  The Aviator catalog on APIs.io includes 1 Spectral governance ruleset.


  Aviator''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, FAQ, and 40 more developer resources.'
plans:
- name: Aviator Plans Pricing
  plan_count: 5
  slug: aviator-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Aviator Rate Limits
  slug: aviator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Aviator API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: aviator-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    base: 49.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aviator Authentication
  slug: aviator-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Aviator Domain Security
  slug: aviator-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Aviator Vulnerability Disclosure
  slug: aviator-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Aviator Trust Center
  slug: aviator-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: aviator-queue-pull-request
  slug: aviator-queue-pull-request
  url: https://artifacts.apis.io/aviator/skills/aviator-queue-pull-request.md
slug: aviator
tags:
- Company
- Developer Tools
- Merge Queue
- Code Review
- Continuous Integration
- Release Management
- Stacked Pull Requests
- GraphQL
- Webhook
- Artificial Intelligence
website: https://www.aviator.co/
---
