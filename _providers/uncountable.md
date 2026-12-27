---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Uncountable External API is the authenticated REST surface of the Uncountable R&D platform. Its documented entry point is the list_entities endpoint, which returns rows from a Listing Configuratio
  name: Uncountable External API
  slug: uncountable-external-api
- description: Uncountable ships a first-party hosted Model Context Protocol server at the /mcp path of each customer environment (https://app.uncountable.com/mcp for the US deployment, https://appeu.uncountable.com
  name: Uncountable MCP Server
  slug: uncountable-mcp
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://www.uncountable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.support.uncountable.com/knowledge-base/
- group: docs
  title: ''
  type: APIReference
  url: https://app.uncountable.com/docs
- group: operate
  title: ''
  type: Support
  url: https://www.support.uncountable.com/
- group: company
  title: ''
  type: Blog
  url: https://www.uncountable.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.support.uncountable.com/article-categories/getting-started/
- group: operate
  href: https://artifacts.apis.io/uncountable/changelog/uncountable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uncountable-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://app.uncountable.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uncountable.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uncountable.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.uncountable.com/uncountable-security
- group: auth
  title: ''
  type: Compliance
  url: https://www.uncountable.com/uncountable-security
- group: agent
  href: https://artifacts.apis.io/uncountable/mcp/uncountable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uncountable-mcp.yml
- group: auth
  href: https://artifacts.apis.io/uncountable/authentication/uncountable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uncountable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uncountable/scopes/uncountable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uncountable-scopes.yml
- group: agent
  href: https://artifacts.apis.io/uncountable/well-known/uncountable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uncountable-well-known.yml
- group: agent
  href: https://artifacts.apis.io/uncountable/llms/uncountable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uncountable-llms.txt
- group: design
  href: https://artifacts.apis.io/uncountable/conventions/uncountable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uncountable-conventions.yml
- group: design
  href: https://artifacts.apis.io/uncountable/errors/uncountable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uncountable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uncountable/conformance/uncountable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uncountable-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uncountable/security/uncountable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uncountable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uncountable/security/uncountable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uncountable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uncountable/security/uncountable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uncountable-trust-center.yml
- group: design
  href: https://artifacts.apis.io/uncountable/lifecycle/uncountable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uncountable-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/uncountable/rate-limits/uncountable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uncountable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uncountable/plans/uncountable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uncountable-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/uncountable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uncountable/data-model/uncountable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uncountable-data-model.yml
- group: build
  href: https://artifacts.apis.io/uncountable/packages/uncountable-packages.yml
  title: ''
  type: Packages
  url: packages/uncountable-packages.yml
- group: commercial
  href: https://artifacts.apis.io/uncountable/terms/uncountable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uncountable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uncountable/privacy/uncountable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uncountable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uncountable/compliance/uncountable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/uncountable-compliance.yml
- group: other
  href: https://artifacts.apis.io/uncountable/eligibility/uncountable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uncountable-eligibility.yml
created: '2026-09-01'
description: Uncountable is a unified laboratory informatics and R&D data platform for enterprise research organizations, replacing disconnected LIMS, ELN, QMS and PLM tools with a single cloud system that centralizes experimental data, accelerates formulation work, and supports AI-driven discovery across chemicals, advanced materials, batteries, plastics, coatings, food and life sciences. The platform is delivered as a multi-region SaaS application (US and EU deployments) and exposes an authenticated External API plus a hosted, OAuth-protected Model Context Protocol (MCP) server so agents and integration tooling can read platform data, alongside SFTP and instrument/ERP connectors.
image: https://cdn.prod.website-files.com/5dd1e506c5a7edfbd95f37e2/64138d793d519dafccc6295f_opengraph.png
layout: provider
mcp_servers:
- description: A first-party, hosted Model Context Protocol server exposed at the /mcp path of every Uncountable environment. It is a remote endpoint an MCP client POSTs to directly — there is no npx/pip package and
  name: Uncountable MCP Server
  slug: uncountable-mcp-server
modified: '2026-09-01'
name: Uncountable
nav: Providers
network: true
overview: 'Uncountable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laboratory Informatics, LIMS, Electronic Lab Notebook, and R&D Data Management.


  Uncountable''s developer surface includes documentation, API reference, support, engineering blog, getting-started guide, changelog, authentication, and 26 more developer resources.'
plans:
- name: Uncountable Plans Pricing
  plan_count: 0
  slug: uncountable-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Uncountable Rate Limits
  slug: uncountable-rate-limits
scopes:
- name: Uncountable Scopes
  scope_count: 3
  slug: uncountable-scopes
  summary_line: 3 scopes · authorization_code/refresh_token
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    base: 34.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.7
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 38.7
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
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uncountable/uncountable-2026-09-02T164847.png
security:
- kind: authentication
  name: Uncountable Authentication
  slug: uncountable-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Uncountable Domain Security
  slug: uncountable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Uncountable Vulnerability Disclosure
  slug: uncountable-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Uncountable Trust Center
  slug: uncountable-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO 22301:2019, GDPR, 21 CFR Part 11, EU GMP Annex 11, ISO/IEC 17025
skill_count: 1
skills:
- name: uncountable-list-entities
  slug: uncountable-list-entities
  url: https://artifacts.apis.io/uncountable/skills/uncountable-list-entities.md
slug: uncountable
tags:
- Company
- Laboratory Informatics
- LIMS
- Electronic Lab Notebook
- R&D Data Management
- PLM
- Quality Management
- Materials Science
- Chemicals
- Artificial Intelligence
- MCP
website: https://www.uncountable.com/
---
