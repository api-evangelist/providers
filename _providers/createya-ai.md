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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Createya Agentic Access
  operation_count: 8
  slug: createya-ai-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.createya.ai
  baseurl_source: declared
  description: The Balance API from Createya — 1 operation(s) for balance.
  name: Createya Balance API
  slug: createya-ai-balance-api
- baseURL: https://api.createya.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Healthz API from Createya — 1 operation(s) for healthz.
  name: Createya Healthz API
  slug: createya-ai-healthz-api
- baseURL: https://api.createya.ai
  baseurl_source: declared
  description: The Mcp API from Createya — 1 operation(s) for mcp.
  name: Createya MCP API
  slug: createya-ai-mcp-api
- baseURL: https://api.createya.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from Createya — 1 operation(s) for models.
  name: Createya Models API
  slug: createya-ai-models-api
- baseURL: https://api.createya.ai
  baseurl_source: declared
  description: The Run API from Createya — 1 operation(s) for run.
  name: Createya Run API
  slug: createya-ai-run-api
- baseURL: https://api.createya.ai
  baseurl_source: declared
  description: The Runs API from Createya — 1 operation(s) for runs.
  name: Createya Runs API
  slug: createya-ai-runs-api
- baseURL: https://api.createya.ai
  baseurl_source: declared
  description: The Uploads API from Createya — 2 operation(s) for uploads.
  name: Createya Uploads API
  slug: createya-ai-uploads-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/createya-ai/capabilities/createya-ai-capability-edges.yml
  title: Createya Business Capability Map
  type: CapabilityMap
  url: capabilities/createya-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/createya-ai/agentic-access/createya-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/createya-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/createya-ai/rate-limits/createya-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/createya-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/createya-ai/rules/createya-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/createya-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/createya-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/createya-ai/changelog/createya-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/createya-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/createya-ai/conventions/createya-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/createya-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/createya-ai/sandbox/createya-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/createya-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://createya.ai/privacy
- group: auth
  href: https://artifacts.apis.io/createya-ai/scopes/createya-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/createya-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/createya-ai/lifecycle/createya-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/createya-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/createya-ai/errors/createya-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/createya-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/createya-ai/errors/createya-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/createya-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/createya-ai/conformance/createya-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/createya-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/createya-ai/overlays/createya-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/createya-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/createya-ai/llms/createya-ai-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/createya-ai-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/createya-ai/llms/createya-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/createya-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/createya-ai/mcp/createya-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/createya-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/createya-ai/mcp/createya-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/createya-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/createya-ai/well-known/createya-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/createya-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/createya-ai/well-known/createya-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/createya-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/createya-ai/hosts/createya-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/createya-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/createya-ai/integrations/createya-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/createya-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/createya-ai/authentication/createya-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/createya-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/createya-ai/security/createya-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/createya-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/createya-ai/security/createya-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/createya-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://createya.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.createya.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.createya.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.createya.ai/api/rest
- group: company
  title: ''
  type: Blog
  url: https://createya.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://createya.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://createya.ai/offer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Createya-ai
- group: commercial
  href: https://artifacts.apis.io/createya-ai/terms/createya-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/createya-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/createya-ai/privacy/createya-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/createya-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/createya-ai/eligibility/createya-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/createya-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/createya-ai/ai-preferences/createya-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/createya-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/createya-ai/data-license/createya-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/createya-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/createya-ai/Createya-mcp
created: '2026-11-04'
description: Createya (createya.ai) is a Russian AI content-generation platform that aggregates 100+ third-party neural network models (image, video, audio and text, e.g. FLUX, Nano Banana, GPT Image, Kling, Veo, Sora, Midjourney, Suno, ElevenLabs) behind a single credit-based account payable in rubles, accessible without VPN. Developers can call all models through one REST API (POST /v1/run with {model, input} on api.createya.ai) or via the Createya MCP server for Claude, Cursor, Cline, Windsurf and Codex. The service is operated by sole proprietor ИП Оганесян Артур Патваканович (INN 770372906310, OGRNIP 318774600215091).
image: https://createya.ai/og-image.jpg?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at api.createya.ai over streamable HTTP requiring OAuth; 6 tools listed.
  name: Createya MCP Server
  slug: createya-ai-image-video-generation
modified: '2026-11-04'
name: Createya
nav: Providers
network: true
overview: 'Createya publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Balance API, Healthz API, MCP API, and 4 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  The Createya catalog on APIs.io includes 1 Spectral governance ruleset.


  Createya''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, and 33 more developer resources.'
plans:
- name: Createya Plans Pricing
  plan_count: 0
  slug: createya-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Createya Rate Limits
  slug: createya-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Createya API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: createya-ai-rules
scopes:
- name: Createya Scopes
  scope_count: 2
  slug: createya-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 17.9
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.59
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 49.9
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Createya Authentication
  slug: createya-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Createya Domain Security
  slug: createya-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Createya Vulnerability Disclosure
  slug: createya-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: character-sheet
  slug: createya-ai-character-sheet
  url: https://artifacts.apis.io/createya-ai/skills/createya-ai-character-sheet.md
- name: createya-batch
  slug: createya-ai-createya-batch
  url: https://artifacts.apis.io/createya-ai/skills/createya-ai-createya-batch.md
- name: createya
  slug: createya-ai-createya
  url: https://artifacts.apis.io/createya-ai/skills/createya-ai-createya.md
- name: creative-director
  slug: createya-ai-creative-director
  url: https://artifacts.apis.io/createya-ai/skills/createya-ai-creative-director.md
slug: createya-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Audio Generation
- Model Aggregator
- MCP
website: https://createya.ai/
---
