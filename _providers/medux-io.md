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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: Medux Agentic Access
  operation_count: 74
  slug: medux-io-agentic-access
  summary_line: 74 operations · 68 acting
api_count: 2
apis:
- description: 'Medux-hosted remote MCP server (Streamable HTTP) exposing the Medux media capabilities as tools with stable mcp_tool_id names; authenticates with OAuth (authorization code + PKCE, scope mcp:tools) or '
  name: Medux MCP Server
  slug: medux-mcp
- baseURL: https://api.medux.io
  baseurl_source: declared
  description: The AI Avatar API from Medux, for ai avatar.
  name: Medux AI Avatar API
  slug: medux-io-ai-avatar-api
- baseURL: https://api.medux.io
  baseurl_source: declared
  description: The Developer Tools API from Medux, for developer tools.
  name: Medux Developer Tools API
  slug: medux-io-developer-tools-api
- baseURL: https://api.medux.io
  baseurl_source: declared
  description: The Documents & PDF API from Medux, for documents & pdf.
  name: Medux Documents & PDF API
  slug: medux-io-documents-pdf-api
- baseURL: https://api.medux.io
  baseurl_source: declared
  description: The Image API from Medux, for image.
  name: Medux Image API
  slug: medux-io-image-api
- baseURL: https://api.medux.io
  baseurl_source: declared
  description: The Video API from Medux, for video.
  name: Medux Video API
  slug: medux-io-video-api
- baseURL: https://api.medux.io
  baseurl_source: declared
  description: The Voice & Audio API from Medux, for voice & audio.
  name: Medux Voice & Audio API
  slug: medux-io-voice-audio-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/medux-io/agentic-access/medux-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medux-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/medux-io/rate-limits/medux-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medux-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medux-io/plans/medux-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medux-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/medux-io/rules/medux-io-rules.yml
  title: ''
  type: Spectral
  url: rules/medux-io-rules.yml
- group: design
  href: https://artifacts.apis.io/medux-io/vocabulary/medux-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medux-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/medux-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/medux-io/cli/medux-io-cli.yml
  title: ''
  type: CLI
  url: cli/medux-io-cli.yml
- group: design
  href: https://artifacts.apis.io/medux-io/conventions/medux-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medux-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/MeduxIO/medux-mcp-examples/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/medux-io/security/medux-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medux-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/medux-io/authentication/medux-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medux-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/medux-io/scopes/medux-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medux-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/medux-io/lifecycle/medux-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/medux-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medux-io/lifecycle/medux-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medux-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medux-io/errors/medux-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/medux-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/medux-io/conformance/medux-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medux-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/medux-io/mcp/medux-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/medux-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/medux-io/mcp/medux-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/medux-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/medux-io/well-known/medux-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medux-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/medux-io/hosts/medux-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/medux-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/medux-io/integrations/medux-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/medux-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/medux-io/vendors/medux-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/medux-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/medux-io/security/medux-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medux-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medux.io/
- group: docs
  title: ''
  type: APIReference
  url: https://medux.io/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://medux.io/overview/api
- group: start
  title: ''
  type: GettingStarted
  url: https://medux.io/overview/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MeduxIO
- group: commercial
  title: ''
  type: Pricing
  url: https://medux.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medux.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medux.io/terms
- group: operate
  title: ''
  type: Support
  url: https://medux.io/support
- group: other
  title: ''
  type: Playground
  url: https://medux.io/playground
- group: company
  title: ''
  type: Blog
  url: https://medux.io/blogs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/MeduxIO/medux-api-examples
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://medux.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://medux.io/privacy
created: '2026-12-25'
description: 'Medux is a media layer for AI agents: one Medux API key, credit balance and asynchronous task system gives access to AI video, image, voice and avatar generation, face/head/outfit swap, video and audio editing, watermark and object removal, and PDF/Office document conversion. It is exposed as a REST API at api.medux.io, a hosted remote MCP server at medux.io/mcp (OAuth or API key), and the medux-cli command line client on npm.'
image: https://cdn.medux.io/medux-ssr/videos/home-v2/hero-poster.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at medux.io over streamable HTTP requiring OAuth; 69 tools listed.
  name: Medux MCP Server
  slug: io-github-meduxio-medux
modified: '2026-12-25'
name: Medux
nav: Providers
network: true
overview: 'Medux publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI Avatar API, Developer Tools API, Documents & PDF API, and 4 more. Tagged areas include Company, AI Video, Image Generation, Text-to-Speech, and Voice Cloning.


  The Medux catalog on APIs.io includes 1 Spectral governance ruleset.


  Medux''s developer surface includes CLI, authentication, API reference, documentation, getting-started guide, pricing, support, and 30 more developer resources.'
plans:
- name: Medux Plans Pricing
  plan_count: 4
  slug: medux-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 12
  name: Medux Rate Limits
  slug: medux-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Medux API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: medux-io-rules
scopes:
- name: Medux Scopes
  scope_count: 1
  slug: medux-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 17.9
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 55.3
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Medux Authentication
  slug: medux-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Medux Domain Security
  slug: medux-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Medux Vulnerability Disclosure
  slug: medux-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: medux-io-convert-document
  slug: medux-io-convert-document
  url: https://artifacts.apis.io/medux-io/skills/medux-io-convert-document.md
- name: medux-io-generate-video
  slug: medux-io-generate-video
  url: https://artifacts.apis.io/medux-io/skills/medux-io-generate-video.md
- name: medux-io-voice-clone-and-speech
  slug: medux-io-voice-clone-and-speech
  url: https://artifacts.apis.io/medux-io/skills/medux-io-voice-clone-and-speech.md
slug: medux-io
tags:
- Company
- AI Video
- Image Generation
- Text-to-Speech
- Voice Cloning
- Avatars
- Media Processing
- Document Conversion
- MCP
- Generative AI
website: https://medux.io/
---
