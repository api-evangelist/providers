---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VidMob Agentic Access
  operation_count: 11
  slug: vidmob-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 3
apis:
- description: Hosted remote MCP server exposing Vidmob creative intelligence to AI agents — organization and ad-account structure, media-library search, creative scoring, AI-detected creative attributes, full asset
  name: Vidmob MCP Server
  slug: vidmob-mcp-server
- baseURL: https://public-api.vidmob.com
  baseurl_source: declared
  description: The Media API from VidMob — 5 operation(s) for media.
  name: VidMob Media API
  slug: vidmob-media-api
- baseURL: https://public-api.vidmob.com
  baseurl_source: declared
  description: The Organization API from VidMob — 1 operation(s) for organization.
  name: VidMob Organization API
  slug: vidmob-organization-api
- baseURL: https://public-api.vidmob.com
  baseurl_source: declared
  description: The Scoring API from VidMob — 4 operation(s) for scoring.
  name: VidMob Scoring API
  slug: vidmob-scoring-api
- baseURL: https://public-api.vidmob.com
  baseurl_source: declared
  description: The Workspaces API from VidMob — 1 operation(s) for workspaces.
  name: VidMob Workspaces API
  slug: vidmob-workspaces-api
artifact_total: 19
collections:
- collection_type: open
  name: Vidmob Media API
  slug: open-vidmob-media-api
- collection_type: open
  name: public-api Organization API
  slug: open-vidmob-organization-api
- collection_type: open
  name: creative Scoring API
  slug: open-vidmob-scoring-api
- collection_type: open
  name: public-api Workspaces API
  slug: open-vidmob-workspaces-api
common:
- group: agent
  href: https://artifacts.apis.io/vidmob/agentic-access/vidmob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidmob-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://vidmob.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vidmob-api-docs.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://vidmob-api-docs.readme.io/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://vidmob-api-docs.readme.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://vidmob-api-docs.readme.io/docs/glossary
- group: operate
  title: ''
  type: Support
  url: https://help.vidmob.com/en/
- group: company
  title: ''
  type: Blog
  url: https://vidblog.vidmob.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VidMob
- group: start
  title: ''
  type: SignUp
  url: https://acs.vidmob.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidmob.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidmob.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vidmob.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.vidmob.com/
- group: auth
  href: https://artifacts.apis.io/vidmob/security/vidmob-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vidmob-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vidmob/authentication/vidmob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidmob-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vidmob/scopes/vidmob-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vidmob-scopes.yml
- group: design
  href: https://artifacts.apis.io/vidmob/conventions/vidmob-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vidmob-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidmob/conventions/vidmob-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vidmob-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidmob/errors/vidmob-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidmob-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidmob/errors/vidmob-no-data-codes.yml
  title: Vidmob NO_DATA root-cause result codes
  type: ErrorCatalog
  url: errors/vidmob-no-data-codes.yml
- group: build
  href: https://artifacts.apis.io/vidmob/mcp/vidmob-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vidmob-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/vidmob/overlays/vidmob-creative-scoring-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vidmob-creative-scoring-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vidmob/lifecycle/vidmob-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vidmob-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vidmob/conformance/vidmob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidmob-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidmob/well-known/vidmob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidmob-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vidmob/security/vidmob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidmob-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vidmob/data-model/vidmob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidmob-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vidmob/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vidmob/llms/vidmob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidmob-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidmob/mcp/vidmob-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vidmob-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/vidmob/terms/vidmob-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vidmob-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vidmob/privacy/vidmob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vidmob-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vidmob/compliance/vidmob-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vidmob-compliance.yml
- group: other
  href: https://artifacts.apis.io/vidmob/eligibility/vidmob-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vidmob-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vidmob/ai-preferences/vidmob-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vidmob-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vidmob/data-license/vidmob-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vidmob-data-license.yml
created: '2026-08-05'
description: Vidmob is a creative data platform that connects creative production to media performance for brands and agencies. Its AI analyzes the elements inside an ad creative — on-screen text, logos, objects, scenes, audio cues, storytelling approach, calls-to-action — and joins those detections to in-flight performance across Meta, TikTok, Google Ads, DV360, LinkedIn, Pinterest, Snapchat, Reddit, Amazon Advertising, The Trade Desk and Yahoo DSP. The Vidmob Public API exposes two programmatic capabilities on https://public-api.vidmob.com/v1 — Creative Scoring, which evaluates a media asset against configured brand and channel guidelines and returns a weighted score plus a per-guideline pass/fail breakdown, and Creative Aperture (Creative Tags), which returns structured AI-detected creative attributes for an asset. Both are asynchronous submit-then-poll surfaces bound to an Organization and its Workspaces. Vidmob also runs a hosted remote MCP server at https://mcp.vidmob.com/mcp with
  OAuth + PKCE, dynamic client registration and scope-gated tool visibility, so agents on Claude, ChatGPT, Gemini Enterprise or a customer's own framework can query creative inventory, scores, attributes and performance directly.
image: https://vidmob.com/hubfs/VM_FaviconArtboard%201.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vidmob.com over HTTP.
  name: VidMob MCP Server
  slug: vidmob
modified: '2026-08-05'
name: VidMob
nav: Providers
network: true
overview: 'VidMob publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Media API, Organization API, Scoring API, and 2 more. Tagged areas include Creative Intelligence, Creative Data, Advertising, Marketing, and Media Measurement.


  The VidMob catalog on APIs.io includes 1 Spectral governance ruleset.


  VidMob''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: VidMob API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 6
  slug: vidmob-rules
scopes:
- name: VidMob Scopes
  scope_count: 12
  slug: vidmob-scopes
  summary_line: 12 scopes · authorizationCode/refreshToken/jwtBearer
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 51.7
    discoverability: 80.0
    operational_transparency: 19.0
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vidmob/vidmob-2026-08-17T082749.png
security:
- kind: authentication
  name: VidMob Authentication
  slug: vidmob-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: VidMob Domain Security
  slug: vidmob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: VidMob Trust Center
  slug: vidmob-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Browse Vidmob scorecards and scoring guidelines
  slug: vidmob-browse-scorecards-and-guidelines
  url: https://artifacts.apis.io/vidmob/skills/vidmob-browse-scorecards-and-guidelines.md
- name: Score an external creative asset with Vidmob
  slug: vidmob-score-an-external-asset
  url: https://artifacts.apis.io/vidmob/skills/vidmob-score-an-external-asset.md
- name: Tag creative assets with Vidmob Creative Aperture
  slug: vidmob-tag-creative-with-aperture
  url: https://artifacts.apis.io/vidmob/skills/vidmob-tag-creative-with-aperture.md
slug: vidmob
tags:
- Creative Intelligence
- Creative Data
- Advertising
- Marketing
- Media Measurement
- Video
- Computer Vision
- Creative Analytics
- AdTech
- MCP
- Agent-Native
- MarTech
website: https://vidmob.com/
---
