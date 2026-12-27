---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Identity Forge Agentic Access
  operation_count: 22
  slug: identityforge-io-agentic-access
  summary_line: 22 operations · 8 acting
api_count: 1
apis:
- description: Local stdio Model Context Protocol server and CLI shipped as the identityforge npm package (npx -y identityforge@latest mcp), registered in the official MCP Registry as io.identityforge/mcp. It expose
  name: Identity Forge MCP Server
  slug: identity-forge-mcp-server
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: Authentication and key management
  name: Identity Forge Auth API
  slug: identityforge-io-auth-api
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: Brand project management, variations, mockups, and client shares
  name: Identity Forge Brand Projects API
  slug: identityforge-io-brand-projects-api
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: Image directions, interface styles, and page recipes
  name: Identity Forge Collections API
  slug: identityforge-io-collections-api
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: Browse, create, export, and manage design kits
  name: Identity Forge Design Kits API
  slug: identityforge-io-design-kits-api
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: API manifest and machine-readable documentation
  name: Identity Forge Discovery API
  slug: identityforge-io-discovery-api
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: Naming projects and domain research
  name: Identity Forge Naming API
  slug: identityforge-io-naming-api
- baseURL: https://identityforge.io
  baseurl_source: declared
  description: Kit version history and diffs
  name: Identity Forge Versioning API
  slug: identityforge-io-versioning-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/identityforge-io/agentic-access/identityforge-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/identityforge-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/identityforge-io/rate-limits/identityforge-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/identityforge-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/identityforge-io/plans/identityforge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/identityforge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/rules/identityforge-io-rules.yml
  title: ''
  type: Spectral
  url: rules/identityforge-io-rules.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/vocabulary/identityforge-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/identityforge-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/identityforge-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/identityforge-io/cli/identityforge-io-cli.yml
  title: ''
  type: CLI
  url: cli/identityforge-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/identityforge-io/changelog/identityforge-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/identityforge-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/conventions/identityforge-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/identityforge-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/conventions/identityforge-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/identityforge-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/KasayoDotCom/identityforge-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/identityforge-io/security/identityforge-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/identityforge-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/identityforge-io/scopes/identityforge-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/identityforge-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/lifecycle/identityforge-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/identityforge-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/errors/identityforge-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/identityforge-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/errors/identityforge-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/identityforge-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/identityforge-io/conformance/identityforge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/identityforge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/identityforge-io/llms/identityforge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/identityforge-io-llms.txt
- group: build
  href: https://artifacts.apis.io/identityforge-io/mcp/identityforge-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/identityforge-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/identityforge-io/mcp/identityforge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/identityforge-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/identityforge-io/hosts/identityforge-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/identityforge-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/identityforge-io/integrations/identityforge-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/identityforge-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/identityforge-io/packages/identityforge-io-packages.yml
  title: ''
  type: SDKs
  url: packages/identityforge-io-packages.yml
- group: build
  href: https://artifacts.apis.io/identityforge-io/packages/identityforge-io-packages.yml
  title: ''
  type: Packages
  url: packages/identityforge-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://identityforge.io/
- group: auth
  href: https://artifacts.apis.io/identityforge-io/authentication/identityforge-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/identityforge-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/identityforge-io/security/identityforge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/identityforge-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://identityforge.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://identityforge.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://identityforge.io/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://identityforge.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://identityforge.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://identityforge.io/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://identityforge.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://identityforge.io/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KasayoDotCom
- group: docs
  title: For AI agents
  type: Documentation
  url: https://identityforge.io/for-agents
created: '2026-12-25'
description: Identity Forge is an AI design-kit platform operated by Kasayo e.K. in Munich, Germany. It publishes complete, implementation-ready brand systems (semantic color tokens in light and dark, typography, layout, motifs and a DESIGN.md, with shadcn, Tailwind and DTCG exports) that coding agents and web builders browse, match and apply, plus brand projects with client share links, brand naming boards and domain research. It exposes a public REST API with an OpenAPI 3.1 contract and a self-describing manifest, a CLI and a local stdio MCP server distributed on npm, and a shadcn registry for free kits.
image: https://identityforge.io/opengraph-image.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 57 tools listed.
  name: Identity Forge MCP Server
  slug: io-identityforge-mcp
modified: '2026-12-25'
name: Identity Forge
nav: Providers
network: true
overview: 'Identity Forge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Brand Projects API, Collections API, and 5 more. Tagged areas include Company, Design Systems, Design Tokens, Branding, and AI Agents.


  The Identity Forge catalog on APIs.io includes 1 Spectral governance ruleset.


  Identity Forge''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: Identity Forge Plans Pricing
  plan_count: 5
  slug: identityforge-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Identity Forge Rate Limits
  slug: identityforge-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Identity Forge API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: identityforge-io-rules
scopes:
- name: Identity Forge Scopes
  scope_count: 4
  slug: identityforge-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.79
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Identity Forge Authentication
  slug: identityforge-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Identity Forge Domain Security
  slug: identityforge-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Identity Forge Vulnerability Disclosure
  slug: identityforge-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: author-kit-and-brand-project
  slug: identityforge-io-author-kit-and-brand-project
  url: https://artifacts.apis.io/identityforge-io/skills/identityforge-io-author-kit-and-brand-project.md
- name: find-and-export-design-kit
  slug: identityforge-io-find-and-export-design-kit
  url: https://artifacts.apis.io/identityforge-io/skills/identityforge-io-find-and-export-design-kit.md
- name: identityforge
  slug: identityforge-io-identityforge-provider-skill
  url: https://artifacts.apis.io/identityforge-io/skills/identityforge-io-identityforge-provider-skill.md
slug: identityforge-io
tags:
- Company
- Design Systems
- Design Tokens
- Branding
- AI Agents
- MCP
- Developer Tools
- Domain Names
website: https://identityforge.io/
---
