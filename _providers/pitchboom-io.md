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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 12.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (io.pitchboom/pitchboom in the official MCP Registry, Streamable HTTP transport) that lets AI assistants prepare, price, launch, edit and download motion-design video ads, with a quo
  name: pitchboom MCP Server
  slug: pitchboom-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/pitchboom-io/plans/pitchboom-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitchboom-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pitchboom-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/pitchboom-io/changelog/pitchboom-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pitchboom-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pitchboom-io/conventions/pitchboom-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pitchboom-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pitchboom-io/authentication/pitchboom-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pitchboom-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pitchboom-io/scopes/pitchboom-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pitchboom-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pitchboom-io/lifecycle/pitchboom-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pitchboom-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pitchboom-io/errors/pitchboom-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pitchboom-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pitchboom-io/conformance/pitchboom-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pitchboom-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pitchboom-io/mcp/pitchboom-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pitchboom-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pitchboom-io/hosts/pitchboom-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pitchboom-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pitchboom-io/integrations/pitchboom-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pitchboom-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pitchboom-io/vendors/pitchboom-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pitchboom-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pitchboom-io/security/pitchboom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchboom-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pitchboom.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pitchboom.io/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchboom.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchboom.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchboom.io/legal/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/arseneHuot/pitchboom
- group: operate
  title: ''
  type: Support
  url: https://github.com/arseneHuot/pitchboom/issues
coverage:
  checked: '2026-12-25'
  detail: pitchboom ships only a remote MCP server (https://pitchboom.io/api/mcp) documented in its GitHub README and MCP Registry entry, with no OpenAPI, AsyncAPI or GraphQL contract in the repo, and on 2026-12-25 every pitchboom.io path, including the MCP endpoint, answered HTTP 503 (Vercel paused deployment), so no live tools/list or spec path could be read.
  evidence:
  - status: 503
    url: https://pitchboom.io/
  - status: 503
    url: https://pitchboom.io/docs/mcp
  - status: 503
    url: https://pitchboom.io/openapi.json
  - status: 503
    url: https://pitchboom.io/api/mcp
  - status: 200
    url: https://github.com/arseneHuot/pitchboom
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: pitchboom (pitchboom.io) is an AI motion-design studio for video ads. From a product URL or a short brief it writes the script, builds an editable storyboard, adds a voice-over and music, and renders MP4 videos in 16:9, 9:16, 1:1, 4:5 and 3:4 formats with a brand kit for logos, colors, fonts and tone. It publishes a remote MCP server (io.pitchboom/pitchboom in the official MCP Registry) at https://pitchboom.io/api/mcp, authenticated with a personal API key on paid plans, so AI assistants such as Claude Code, Cursor, VS Code, Gemini CLI and Codex can prepare, price, launch, edit and download videos, with a quote approved before any credits are spent.
image: https://pitchboom.io/brand/pitchboom-icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at pitchboom.io over streamable HTTP requiring OAuth; 24 tools listed.
  name: pitchboom MCP Server
  slug: pitchboom-mcp-server
modified: '2026-12-25'
name: pitchboom
nav: Providers
network: true
overview: 'pitchboom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Video, Video Generation, Advertising, and Marketing.


  pitchboom''s developer surface includes changelog, authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: pitchboom Plans Pricing
  plan_count: 5
  slug: pitchboom-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: pitchboom Rate Limits
  slug: pitchboom-io-rate-limits
scopes:
- name: pitchboom Scopes
  scope_count: 3
  slug: pitchboom-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 17.9
      score: 28.0
      weight: 0.15
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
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
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: pitchboom Authentication
  slug: pitchboom-io-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: pitchboom Domain Security
  slug: pitchboom-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: pitchboom-video-ads
  slug: pitchboom-io-pitchboom-video-ads
  url: https://artifacts.apis.io/pitchboom-io/skills/pitchboom-io-pitchboom-video-ads.md
slug: pitchboom-io
tags:
- Company
- AI Video
- Video Generation
- Advertising
- Marketing
- Motion Graphics
- MCP
website: https://pitchboom.io/
---
