---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted and local Model Context Protocol server that verifies an AI agent's medication orders and structured medication claims (dose, route, frequency, indication, contraindication, interaction, monito
  name: Orinyx MCP
  slug: orinyx-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/orinyx-io/rate-limits/orinyx-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orinyx-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orinyx-io/plans/orinyx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orinyx-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/orinyx-io/cli/orinyx-io-cli.yml
  title: ''
  type: CLI
  url: cli/orinyx-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/orinyx-io/changelog/orinyx-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orinyx-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/orinyx-io/conventions/orinyx-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orinyx-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orinyx-io/security/orinyx-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orinyx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orinyx-io/authentication/orinyx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orinyx-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orinyx-io/scopes/orinyx-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orinyx-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/orinyx-io/lifecycle/orinyx-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orinyx-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orinyx-io/conformance/orinyx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orinyx-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orinyx-io/llms/orinyx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orinyx-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/orinyx-io/mcp/orinyx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orinyx-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orinyx-io/well-known/orinyx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orinyx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/orinyx-io/hosts/orinyx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orinyx-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/orinyx-io/integrations/orinyx-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orinyx-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orinyx-io/vendors/orinyx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orinyx-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/orinyx-io/packages/orinyx-io-packages.yml
  title: ''
  type: SDKs
  url: packages/orinyx-io-packages.yml
- group: build
  href: https://artifacts.apis.io/orinyx-io/packages/orinyx-io-packages.yml
  title: ''
  type: Packages
  url: packages/orinyx-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/lexthirteen-ai/orinyx-mcp/security/advisories/new
- group: auth
  href: https://artifacts.apis.io/orinyx-io/security/orinyx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orinyx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orinyx.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://orinyx.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://orinyx.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://orinyx.io/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://orinyx.io/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://orinyx.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lexthirteen-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/lexthirteen-ai/orinyx-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://orinyx.io/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orinyx.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://github.com/lexthirteen-ai/orinyx-mcp/issues
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orinyx/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://orinyx.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://orinyx.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://orinyx.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://orinyx.io/mcp
  - status: 200
    url: https://orinyx.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Orinyx (Orinyx Inc.) builds independent verification tools for AI in regulated industries, starting with healthcare. Its free Orinyx MCP server checks an AI agent's medication orders and structured medication claims against cited FDA prescribing-label and OTC monograph text with deterministic rules, so no language model decides a verdict, severity or score. The server is open source under Apache-2.0, published on PyPI as orinyx-mcp, listed in the official MCP Registry as io.github.lexthirteen-ai/orinyx-mcp, and offered as a hosted OAuth-protected Streamable HTTP connector. It opened on 2026-11-02 as a limited testing release for synthetic test data only and is not for clinical use; API access with a key is a planned paid product that is not open yet.
image: https://raw.githubusercontent.com/lexthirteen-ai/orinyx-mcp/main/orinyx_mcp/assets/orinyx-star-96.png
layout: provider
mcp_servers:
- description: Remote MCP server at orinyx-mcp.fly.dev requiring OAuth; 21 tools listed.
  name: Orinyx MCP
  slug: io-github-lexthirteen-ai-orinyx-mcp
modified: '2026-12-25'
name: Orinyx
nav: Providers
network: true
overview: 'Orinyx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, MCP, and AI Safety.


  Orinyx''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Orinyx Plans Pricing
  plan_count: 1
  slug: orinyx-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Orinyx Rate Limits
  slug: orinyx-io-rate-limits
scopes:
- name: Orinyx Scopes
  scope_count: 6
  slug: orinyx-io-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.62
      facet: regulatory
      mean: 12.1
      score: 36.2
      weight: 0.15
    base: 36.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orinyx Authentication
  slug: orinyx-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Orinyx Domain Security
  slug: orinyx-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orinyx Vulnerability Disclosure
  slug: orinyx-io-vulnerability-disclosure
  summary_line: contact published
slug: orinyx-io
tags:
- Company
- Healthcare
- Artificial Intelligence
- MCP
- AI Safety
- Medication Safety
- FDA
- Verification
- Open Source
website: https://orinyx.io/
---
