---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Siren Agentic Access
  operation_count: 77
  slug: mysiren-ai-agentic-access
  summary_line: 77 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: The account-webhooks API from Siren — 2 operation(s) for account-webhooks.
  name: Siren Account Webhooks API
  slug: mysiren-ai-account-webhooks-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: Liveness and dependency probes.
  name: Siren Health API
  slug: mysiren-ai-health-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: The programmatic-ads API from Siren — 21 operation(s) for programmatic-ads.
  name: Siren Programmatic Ads API
  slug: mysiren-ai-programmatic-ads-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: Bearer-key generate / render / post.
  name: Siren Programmatic API
  slug: mysiren-ai-programmatic-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: The programmatic-help API from Siren — 1 operation(s) for programmatic-help.
  name: Siren Programmatic Help API
  slug: mysiren-ai-programmatic-help-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: Event cards from a saved design_id.
  name: Siren Studio API
  slug: mysiren-ai-studio-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: The studio-custom-templates API from Siren — 5 operation(s) for studio-custom-templates.
  name: Siren Studio Custom Templates API
  slug: mysiren-ai-studio-custom-templates-api
- baseURL: https://api.mysiren.ai
  baseurl_source: declared
  description: The studio-sessions API from Siren — 7 operation(s) for studio-sessions.
  name: Siren Studio Sessions API
  slug: mysiren-ai-studio-sessions-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/mysiren-ai/capabilities/mysiren-ai-capability-edges.yml
  title: Siren Business Capability Map
  type: CapabilityMap
  url: capabilities/mysiren-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mysiren-ai/agentic-access/mysiren-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mysiren-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mysiren-ai/plans/mysiren-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mysiren-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mysiren-ai/rules/mysiren-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mysiren-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mysiren-ai/json-ld/mysiren-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mysiren-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mysiren-ai/vocabulary/mysiren-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mysiren-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mysiren-ai/data-model/mysiren-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mysiren-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mysiren-ai/changelog/mysiren-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mysiren-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mysiren-ai/authentication/mysiren-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mysiren-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mysiren-ai/errors/mysiren-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mysiren-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mysiren-ai/conformance/mysiren-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mysiren-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mysiren-ai/llms/mysiren-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mysiren-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/mysiren-ai/well-known/mysiren-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mysiren-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/mysiren-ai/well-known/mysiren-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mysiren-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mysiren-ai/hosts/mysiren-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mysiren-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mysiren-ai/vendors/mysiren-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mysiren-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mysiren.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mysiren.ai
- group: auth
  title: ''
  type: Security
  url: https://mysiren.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mysiren.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mysiren.ai/pricing
- group: other
  title: ''
  type: Leadership
  url: https://mysiren.ai/videos/team
- group: docs
  title: ''
  type: Documentation
  url: https://mysiren.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://mysiren.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mysiren.ai/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mysiren.ai`\n\n**Versioning:**
- group: docs
  title: ''
  type: APIReference
  url: https://mysiren.ai/developers
- group: auth
  href: https://artifacts.apis.io/mysiren-ai/security/mysiren-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mysiren-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mysiren-ai/security/mysiren-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysiren-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mysiren.ai/
created: '2026-11-18'
description: Siren AI, Inc. is a Delaware‑registered company founded in 2026 that provides AI‑generated marketing assets. Their platform creates launch videos, ad creatives, and social media posts from a single text prompt, posting automatically to X, LinkedIn, YouTube, and TikTok (with consent). Pricing starts at $9.99 per video with subscription plans ranging from $19 to $149 per month. The service integrates with Claude, Cursor, and ChatGPT via MCP and offers a public API documented at https://mysiren.ai/openapi.json.
image: https://assets.mysiren.ai/marketing/og/siren-root-1811f46c.jpg
json_schemas:
- name: ProgrammaticGenerateRequest
  property_count: 18
  slug: mysiren-ai-programmatic-generate-request
- name: ProgrammaticRunResponse
  property_count: 27
  slug: mysiren-ai-programmatic-run-response
- name: ProgrammaticScheduleRequest
  property_count: 7
  slug: mysiren-ai-programmatic-schedule-request
- name: ProgrammaticScreenIn
  property_count: 10
  slug: mysiren-ai-programmatic-screen-in
- name: StudioGenerateRequest
  property_count: 7
  slug: mysiren-ai-studio-generate-request
- name: WebhookPreview
  property_count: 9
  slug: mysiren-ai-webhook-preview
jsonld:
- class_count: 44
  name: Mysiren Ai Context
  property_count: 129
  slug: mysiren-ai-context
layout: provider
modified: '2026-11-18'
name: Siren
nav: Providers
network: true
overview: 'Siren publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account Webhooks API, Health API, Programmatic Ads API, and 5 more. Tagged areas include Artificial Intelligence, Marketing, Video, Advertising, and Software-as-a-Service.


  The Siren catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Siren''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: Siren Plans Pricing
  plan_count: 3
  slug: mysiren-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Siren API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: mysiren-ai-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 46.5
    discoverability: 85.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Siren Authentication
  slug: mysiren-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Siren Domain Security
  slug: mysiren-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Siren Vulnerability Disclosure
  slug: mysiren-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mysiren-ai
tags:
- Artificial Intelligence
- Marketing
- Video
- Advertising
- Software-as-a-Service
website: https://mysiren.ai/
---
