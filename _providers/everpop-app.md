---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Everpop Agentic Access
  operation_count: 18
  slug: everpop-app-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Campaigns API from Everpop — 3 operation(s) for campaigns.
  name: Everpop Campaigns API
  slug: everpop-app-campaigns-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Clip API from Everpop — 1 operation(s) for clip.
  name: Everpop Clip API
  slug: everpop-app-clip-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Generate API from Everpop — 1 operation(s) for generate.
  name: Everpop Generate API
  slug: everpop-app-generate-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Jobs API from Everpop — 2 operation(s) for jobs.
  name: Everpop Jobs API
  slug: everpop-app-jobs-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Posts API from Everpop — 1 operation(s) for posts.
  name: Everpop Posts API
  slug: everpop-app-posts-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Publish API from Everpop — 1 operation(s) for publish.
  name: Everpop Publish API
  slug: everpop-app-publish-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Receipts API from Everpop — 1 operation(s) for receipts.
  name: Everpop Receipts API
  slug: everpop-app-receipts-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Usage API from Everpop — 1 operation(s) for usage.
  name: Everpop Usage API
  slug: everpop-app-usage-api
- baseURL: https://everpop.app
  baseurl_source: declared
  description: The Videos API from Everpop — 4 operation(s) for videos.
  name: Everpop Videos API
  slug: everpop-app-videos-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/everpop-app/capabilities/everpop-app-capability-edges.yml
  title: Everpop Business Capability Map
  type: CapabilityMap
  url: capabilities/everpop-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/everpop-app/agentic-access/everpop-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everpop-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/everpop-app/plans/everpop-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everpop-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/rules/everpop-app-rules.yml
  title: ''
  type: Spectral
  url: rules/everpop-app-rules.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/json-ld/everpop-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everpop-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/everpop-app/vocabulary/everpop-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everpop-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everpop-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/data-model/everpop-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everpop-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/conventions/everpop-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everpop-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/conventions/everpop-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everpop-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everpop-app/authentication/everpop-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everpop-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/errors/everpop-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everpop-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everpop-app/conformance/everpop-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everpop-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everpop-app/llms/everpop-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everpop-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/everpop-app/mcp/everpop-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everpop-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/everpop-app/well-known/everpop-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/everpop-app-security.txt
- group: agent
  href: https://artifacts.apis.io/everpop-app/well-known/everpop-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everpop-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/everpop-app/hosts/everpop-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everpop-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/everpop-app/vendors/everpop-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everpop-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://everpop.app/status
- group: auth
  title: ''
  type: Security
  url: https://everpop.app/security
- group: company
  title: ''
  type: Newsroom
  url: https://everpop.app/press
- group: auth
  href: https://artifacts.apis.io/everpop-app/security/everpop-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/everpop-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/everpop-app/security/everpop-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everpop-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everpop.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://everpop.app/agents
- group: docs
  title: ''
  type: Documentation
  url: https://everpop.app/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://everpop.app/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://everpop.app/skill.md
- group: operate
  title: ''
  type: Support
  url: mailto:support@everpop.app
- group: company
  title: ''
  type: Blog
  url: https://everpop.app/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://everpop.app/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://everpop.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everpop.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everpop.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://everpop.app/signup
- group: start
  title: ''
  type: Login
  url: https://everpop.app/login
- group: commercial
  href: https://artifacts.apis.io/everpop-app/terms/everpop-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everpop-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everpop-app/privacy/everpop-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everpop-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everpop-app/eligibility/everpop-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everpop-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everpop-app/ai-preferences/everpop-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everpop-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everpop-app/data-license/everpop-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everpop-app-data-license.yml
created: '2026-11-07'
description: Everpop is an AI clipping tool that turns a creator's own uploaded videos into published YouTube Shorts, Instagram Reels and Facebook Reels, plus TikTok drafts the creator posts, never downloads from YouTube, publishes to the creator's own connected channels after their confirmation, and reports 48-hour and 7-day YouTube Analytics receipts for eligible Shorts.
image: https://everpop.app/icon-512.png
json_schemas:
- name: CampaignProofEnvelope
  property_count: 2
  slug: everpop-app-campaign-proof-envelope
- name: ClipJobRefEnvelope
  property_count: 2
  slug: everpop-app-clip-job-ref-envelope
- name: FinalizeUploadEnvelope
  property_count: 2
  slug: everpop-app-finalize-upload-envelope
- name: ImportVideoEnvelope
  property_count: 2
  slug: everpop-app-import-video-envelope
- name: JobRefEnvelope
  property_count: 2
  slug: everpop-app-job-ref-envelope
- name: JobStatusEnvelope
  property_count: 2
  slug: everpop-app-job-status-envelope
- name: PostListEnvelope
  property_count: 3
  slug: everpop-app-post-list-envelope
- name: PublishDestinationsEnvelope
  property_count: 2
  slug: everpop-app-publish-destinations-envelope
- name: PublishEnvelope
  property_count: 2
  slug: everpop-app-publish-envelope
- name: ReceiptListEnvelope
  property_count: 3
  slug: everpop-app-receipt-list-envelope
- name: UploadSlotEnvelope
  property_count: 2
  slug: everpop-app-upload-slot-envelope
- name: UsageEnvelope
  property_count: 2
  slug: everpop-app-usage-envelope
jsonld:
- class_count: 39
  name: Everpop App Context
  property_count: 87
  slug: everpop-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at everpop.app requiring OAuth.
  name: Everpop MCP Server
  slug: everpop-app-mcp-yml
modified: '2026-11-07'
name: Everpop
nav: Providers
network: true
overview: 'Everpop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Campaigns API, Clip API, Generate API, and 6 more. Tagged areas include Video, Artificial Intelligence, Social Media, Shorts, and Reels.


  The Everpop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Everpop''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Everpop Plans Pricing
  plan_count: 4
  slug: everpop-app-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Everpop Rate Limits
  slug: everpop-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Everpop API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: everpop-app-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.16
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 62.1
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Everpop Authentication
  slug: everpop-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Everpop Domain Security
  slug: everpop-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Everpop Vulnerability Disclosure
  slug: everpop-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: create-campaign
  slug: everpop-app-create-campaign
  url: https://artifacts.apis.io/everpop-app/skills/everpop-app-create-campaign.md
- name: publish-clip
  slug: everpop-app-publish-clip
  url: https://artifacts.apis.io/everpop-app/skills/everpop-app-publish-clip.md
slug: everpop-app
tags:
- Video
- Artificial Intelligence
- Social Media
- Shorts
- Reels
website: https://everpop.app/
---
