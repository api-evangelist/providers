---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, JSON-RPC 2.0 over POST) that lets AI agents create projects, generate video, images, voice and music with invideo models, edit timelines with history and branches, '
  name: invideo MCP Server
  slug: invideo-mcp
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/invideo-io/conformance/invideo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invideo-io-conformance.yml
- group: operate
  href: https://artifacts.apis.io/invideo-io/rate-limits/invideo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invideo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/invideo-io/plans/invideo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invideo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/invideo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/invideo-io/cli/invideo-io-cli.yml
  title: ''
  type: CLI
  url: cli/invideo-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/invideo-io/changelog/invideo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/invideo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/invideo-io/conventions/invideo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/invideo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/invideo-io/conventions/invideo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invideo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/invideo-io/authentication/invideo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invideo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/invideo-io/scopes/invideo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/invideo-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.invideo.io/
- group: design
  href: https://artifacts.apis.io/invideo-io/lifecycle/invideo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invideo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invideo-io/errors/invideo-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/invideo-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/invideo-io/llms/invideo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invideo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/invideo-io/mcp/invideo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invideo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/invideo-io/well-known/invideo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invideo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/invideo-io/hosts/invideo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/invideo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/invideo-io/integrations/invideo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/invideo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/invideo-io/vendors/invideo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/invideo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/invideo-io/packages/invideo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/invideo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/invideo-io/packages/invideo-io-packages.yml
  title: ''
  type: Packages
  url: packages/invideo-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/invideo-io/security/invideo-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/invideo-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/invideo-io/security/invideo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invideo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invideo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.invideo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.invideo.io/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.invideo.io/getting-started/agents-models-on-invideo
- group: company
  title: ''
  type: Blog
  url: https://invideo.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://invideo.io/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://invideo.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invideo.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invideo.io/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://invideo.io/signup
- group: operate
  title: ''
  type: Support
  url: https://help.invideo.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invideoio
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.invideo.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://invideo.io/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://invideo.io/privacy-policy/
created: '2026-12-25'
description: 'invideo is an AI video platform that makes and edits video on a real multitrack timeline, for people and for the AI agents they use. It gives access to leading generation models for video, image, voice, music and 3D next to a timeline editor with color, audio and keyframe tools. invideo deliberately ships no API keys: agents reach it through the remote invideo MCP server (OAuth sign-in) or the invideo CLI, and every call runs as a signed-in person in their workspace, spending that workspace''s credits.'
image: https://pro-static-assets.invideo.io/images/large/Pasted_16_10_2026_at_19_54_50_8d5fd22857.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.invideo.io over streamable HTTP requiring OAuth; 40 tools listed.
  name: invideo MCP
  slug: invideo-mcp
modified: '2026-12-25'
name: invideo
nav: Providers
network: true
overview: 'invideo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Video Editing, Artificial Intelligence, and Generative AI.


  invideo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: invideo Plans Pricing
  plan_count: 4
  slug: invideo-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: invideo Rate Limits
  slug: invideo-io-rate-limits
scopes:
- name: invideo Scopes
  scope_count: 3
  slug: invideo-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.89
      facet: regulatory
      mean: 17.9
      score: 43.8
      weight: 0.15
    base: 45.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 76.7
    operational_transparency: 61.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: invideo Authentication
  slug: invideo-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: invideo Domain Security
  slug: invideo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: invideo Trust Center
  slug: invideo-io-trust-center
  summary_line: trust center published
skill_count: 12
skills:
- name: higgsfield-to-invideo
  slug: invideo-io-higgsfield-to-invideo
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-higgsfield-to-invideo.md
- name: hyperframes-to-invideo
  slug: invideo-io-hyperframes-to-invideo
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-hyperframes-to-invideo.md
- name: invideo-cli
  slug: invideo-io-invideo-cli
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-invideo-cli.md
- name: invideo-generate
  slug: invideo-io-invideo-generate
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-invideo-generate.md
- name: invideo-media
  slug: invideo-io-invideo-media
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-invideo-media.md
- name: invideo-pipeline
  slug: invideo-io-invideo-pipeline
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-invideo-pipeline.md
- name: invideo
  slug: invideo-io-invideo-skill
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-invideo-skill.md
- name: invideo-timeline
  slug: invideo-io-invideo-timeline
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-invideo-timeline.md
- name: magnific-to-invideo
  slug: invideo-io-magnific-to-invideo
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-magnific-to-invideo.md
- name: openedit-to-invideo
  slug: invideo-io-openedit-to-invideo
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-openedit-to-invideo.md
- name: remotion-to-invideo
  slug: invideo-io-remotion-to-invideo
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-remotion-to-invideo.md
- name: runway-to-invideo
  slug: invideo-io-runway-to-invideo
  url: https://artifacts.apis.io/invideo-io/skills/invideo-io-runway-to-invideo.md
slug: invideo-io
tags:
- Company
- Video
- Video Editing
- Artificial Intelligence
- Generative AI
- MCP
- Agents
- CLI
website: https://invideo.io/
---
