---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.virtuosis.ai/v1.3
  baseurl_source: declared
  description: The accounts API from Virtuosis Voice Biomarker API — 1 operation(s) for accounts.
  name: Virtuosis Voice Biomarker API Accounts API
  slug: virtuosis-voice-biomarker-api-accounts-api
- baseURL: https://api.virtuosis.ai/v1.3
  baseurl_source: declared
  description: The recordings API from Virtuosis Voice Biomarker API — 2 operation(s) for recordings.
  name: Virtuosis Voice Biomarker API Recordings API
  slug: virtuosis-voice-biomarker-api-recordings-api
- baseURL: https://api.virtuosis.ai/v1.3
  baseurl_source: declared
  description: The usage API from Virtuosis Voice Biomarker API — 1 operation(s) for usage.
  name: Virtuosis Voice Biomarker API Usage API
  slug: virtuosis-voice-biomarker-api-usage-api
- baseURL: https://api.virtuosis.ai/v1.3
  baseurl_source: declared
  conformant_ops: 1
  description: The Ping API from Virtuosis Voice Biomarker API — 1 operation(s) for ping.
  name: Virtuosis Voice Biomarker API Ping API
  slug: virtuosis-voice-biomarker-api-ping-api
artifact_total: 13
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.virtuosis.ai/_mcp/server
- group: other
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/overlays/virtuosis-voice-biomarker-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virtuosis-voice-biomarker-api-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/security/virtuosis-voice-biomarker-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtuosis-voice-biomarker-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/authentication/virtuosis-voice-biomarker-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virtuosis-voice-biomarker-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/well-known/virtuosis-voice-biomarker-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virtuosis-voice-biomarker-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/well-known/virtuosis-voice-biomarker-api-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/virtuosis-voice-biomarker-api-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/mcp/virtuosis-voice-biomarker-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/virtuosis-voice-biomarker-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/mcp/virtuosis-voice-biomarker-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/virtuosis-voice-biomarker-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/llms/virtuosis-voice-biomarker-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virtuosis-voice-biomarker-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/conventions/virtuosis-voice-biomarker-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virtuosis-voice-biomarker-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/errors/virtuosis-voice-biomarker-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virtuosis-voice-biomarker-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/lifecycle/virtuosis-voice-biomarker-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virtuosis-voice-biomarker-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/conformance/virtuosis-voice-biomarker-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virtuosis-voice-biomarker-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/conformance/virtuosis-voice-biomarker-api-conformance.yml
  title: ''
  type: Compliance
  url: conformance/virtuosis-voice-biomarker-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/data-model/virtuosis-voice-biomarker-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/virtuosis-voice-biomarker-api-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/plans/virtuosis-voice-biomarker-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/virtuosis-voice-biomarker-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/rate-limits/virtuosis-voice-biomarker-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/virtuosis-voice-biomarker-api-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.virtuosis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.virtuosis.ai/voice-biomarker-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.virtuosis.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.virtuosis.ai/voice-biomarker-api
- group: operate
  title: ''
  type: Support
  url: https://www.virtuosis.ai/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.virtuosis.ai/#FAQ
- group: company
  title: ''
  type: Blog
  url: https://www.virtuosis.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/virtuosis-ai
- group: start
  title: ''
  type: SignUp
  url: https://www.virtuosis.ai/trial-request
- group: start
  title: ''
  type: Login
  url: https://app.virtuosis.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtuosis.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtuosis.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.virtuosis.ai/
- group: commercial
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/terms/virtuosis-voice-biomarker-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virtuosis-voice-biomarker-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/privacy/virtuosis-voice-biomarker-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtuosis-voice-biomarker-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/eligibility/virtuosis-voice-biomarker-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virtuosis-voice-biomarker-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/ai-preferences/virtuosis-voice-biomarker-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/virtuosis-voice-biomarker-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/virtuosis-voice-biomarker-api/data-license/virtuosis-voice-biomarker-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/virtuosis-voice-biomarker-api-data-license.yml
created: '2026-08-18'
description: Virtuosis exposes a REST API for acoustic/voice-biomarker analysis of speech recordings, delivering health, wellbeing, and communication insights. Applications upload Base64-encoded audio and poll for analysis results across types such as wellbeing, parkinsons, alzheimers, and communication_coach. Access to live API calls requires an approved organization and API key, while documentation, OpenAPI specs, llms.txt, and a hosted MCP server are publicly reachable.
finops:
- has_sources: true
  method: derived
  name: Virtuosis Voice Biomarker API Finops
  primary_unit: ''
  service_category: ''
  slug: virtuosis-voice-biomarker-api-finops
  template: true
image: https://cdn.prod.website-files.com/6655f0e4b329b0c698166458/66aaae517c99095814345e2e_Virtuosis256.png
layout: provider
mcp_servers:
- description: ''
  name: Virtuosis Voice Biomarker API MCP Server
  slug: server
modified: '2026-08-19'
name: Virtuosis Voice Biomarker API
nav: Providers
network: true
overview: 'Virtuosis Voice Biomarker API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Recordings API, Usage API, and 1 more. Tagged areas include Digital Health, Voice Biomarkers, Speech Analysis, acoustic analysis, and Medical Devices.


  The Virtuosis Voice Biomarker API catalog on APIs.io includes 1 Spectral governance ruleset.


  Virtuosis Voice Biomarker API''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 29 more developer resources.'
plans:
- name: Virtuosis Voice Biomarker API Plans Pricing
  plan_count: 0
  slug: virtuosis-voice-biomarker-api-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Virtuosis Voice Biomarker API Rate Limits
  slug: virtuosis-voice-biomarker-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Virtuosis Voice Biomarker API API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 1
  slug: virtuosis-voice-biomarker-api-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.66
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 4.8
  previous_composite: 47.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/virtuosis-voice-biomarker-api/virtuosis-voice-biomarker-api-2026-09-02T170023.png
security:
- kind: authentication
  name: Virtuosis Voice Biomarker API Authentication
  slug: virtuosis-voice-biomarker-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Virtuosis Voice Biomarker API Domain Security
  slug: virtuosis-voice-biomarker-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Analyze a voice recording for wellbeing insights
  slug: virtuosis-voice-biomarker-api-analyze-wellbeing-recording
  url: https://artifacts.apis.io/virtuosis-voice-biomarker-api/skills/virtuosis-voice-biomarker-api-analyze-wellbeing-recording.md
- name: Check credit balance and API health before uploading
  slug: virtuosis-voice-biomarker-api-check-usage-and-entitlements
  url: https://artifacts.apis.io/virtuosis-voice-biomarker-api/skills/virtuosis-voice-biomarker-api-check-usage-and-entitlements.md
slug: virtuosis-voice-biomarker-api
tags:
- Digital Health
- Voice Biomarkers
- Speech Analysis
- acoustic analysis
- Medical Devices
- Mental Health
- Wellbeing
- neurodegenerative screening
- Telehealth
- Remote Monitoring
- communication coaching
- Clinical Research
- Health AI
- Clinical Decision Support
website: https://www.virtuosis.ai/
---
