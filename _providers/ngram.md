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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.ngram.com
  baseurl_source: declared
  description: ngram API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: ngram API
  slug: ngram-api
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/ngram/integrations/ngram-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ngram-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/ngram/rate-limits/ngram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ngram-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ngram/plans/ngram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ngram-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ngram/rules/ngram-rules.yml
  title: ''
  type: Spectral
  url: rules/ngram-rules.yml
- group: design
  href: https://artifacts.apis.io/ngram/json-ld/ngram-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ngram-context.jsonld
- group: design
  href: https://artifacts.apis.io/ngram/vocabulary/ngram-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ngram-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ngram/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ngram/data-model/ngram-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ngram-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ngram/changelog/ngram-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ngram-changelog.yml
- group: design
  href: https://artifacts.apis.io/ngram/conventions/ngram-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ngram-conventions.yml
- group: design
  href: https://artifacts.apis.io/ngram/conventions/ngram-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ngram-conventions.yml
- group: start
  href: https://artifacts.apis.io/ngram/sandbox/ngram-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ngram-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ngram.com/security
- group: auth
  href: https://artifacts.apis.io/ngram/authentication/ngram-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ngram-authentication.yml
- group: operate
  href: https://artifacts.apis.io/ngram/lifecycle/ngram-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ngram-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ngram/lifecycle/ngram-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ngram-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ngram/errors/ngram-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ngram-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ngram/conformance/ngram-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ngram-conformance.yml
- group: other
  href: https://artifacts.apis.io/ngram/overlays/ngram-ngram-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ngram-ngram-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ngram/llms/ngram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ngram-llms.txt
- group: build
  href: https://artifacts.apis.io/ngram/mcp/ngram-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ngram-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ngram/mcp/ngram-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ngram-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ngram/well-known/ngram-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ngram-well-known.yml
- group: other
  href: https://artifacts.apis.io/ngram/hosts/ngram-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ngram-hosts.yml
- group: other
  href: https://artifacts.apis.io/ngram/vendors/ngram-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ngram-vendors.yml
- group: build
  href: https://artifacts.apis.io/ngram/packages/ngram-packages.yml
  title: ''
  type: SDKs
  url: packages/ngram-packages.yml
- group: build
  href: https://artifacts.apis.io/ngram/packages/ngram-packages.yml
  title: ''
  type: Packages
  url: packages/ngram-packages.yml
- group: auth
  href: https://artifacts.apis.io/ngram/security/ngram-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ngram-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ngram/security/ngram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ngram.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ngram.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ngram.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.ngram.com/
- group: operate
  title: ''
  type: Support
  url: https://help.ngram.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ngram.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ngram.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ngram.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ngram.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.ngram.com/security
- group: design
  title: ''
  type: Webhooks
  url: https://www.ngram.com/integrations/webhooks
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.ngram.com/mcp
  - status: 200
    url: https://www.ngram.com/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: ngram is an AI video platform for business teams. It turns prompts, product documentation, slide decks, URLs and screen recordings into on-brand videos with motion graphics, 3D visuals, narrated AI avatars, scripted scene plans and a WYSIWYG timeline editor, then hosts each finished video on its own watch page with embeds, viewer analytics, team collaboration and a public API with webhooks for release automation.
image: https://www.ngram.com/opengraph-image?f86a37ec9de6fb26
json_schemas:
- name: GetApiV1AccountCreditsResponse
  property_count: 2
  slug: ngram-get-api-v1-account-credits-response
- name: PostApiV1AccountCreditsRequest
  property_count: 4
  slug: ngram-post-api-v1-account-credits-request
- name: PostApiV1AccountCreditsResponse
  property_count: 2
  slug: ngram-post-api-v1-account-credits-response
- name: PostApiV1VideosFromtextResponse
  property_count: 2
  slug: ngram-post-api-v1-videos-fromtext-response
- name: PostApiV1VideosFromurlResponse
  property_count: 2
  slug: ngram-post-api-v1-videos-fromurl-response
- name: PostApiV1VideosResolvesettingsResponse
  property_count: 2
  slug: ngram-post-api-v1-videos-resolvesettings-response
jsonld:
- class_count: 10
  name: Ngram Context
  property_count: 9
  slug: ngram-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ngram.com over HTTP requiring OAuth; 12 tools listed.
  name: ngram MCP Server
  slug: ngram
modified: '2026-12-24'
name: ngram
nav: Providers
network: true
overview: 'ngram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Content Creation, Software-as-a-Service, and Media.


  The ngram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ngram''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, support, and 33 more developer resources.'
plans:
- name: ngram Plans Pricing
  plan_count: 5
  slug: ngram-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: ngram Rate Limits
  slug: ngram-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ngram API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: ngram-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 52.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 24.2
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ngram Authentication
  slug: ngram-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ngram Domain Security
  slug: ngram-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ngram Trust Center
  slug: ngram-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: create-a-video-from-a-brief
  slug: ngram-create-a-video-from-a-brief
  url: https://artifacts.apis.io/ngram/skills/ngram-create-a-video-from-a-brief.md
- name: create-a-video-from-a-url
  slug: ngram-create-a-video-from-a-url
  url: https://artifacts.apis.io/ngram/skills/ngram-create-a-video-from-a-url.md
- name: quote-a-video-render
  slug: ngram-quote-a-video-render
  url: https://artifacts.apis.io/ngram/skills/ngram-quote-a-video-render.md
- name: subscribe-to-video-webhooks
  slug: ngram-subscribe-to-video-webhooks
  url: https://artifacts.apis.io/ngram/skills/ngram-subscribe-to-video-webhooks.md
slug: ngram
tags:
- Artificial Intelligence
- Video
- Content Creation
- Software-as-a-Service
- Media
- Marketing
- Training
website: https://www.ngram.com/
---
