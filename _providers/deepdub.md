---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Deepdub Agentic Access
  operation_count: 25
  slug: deepdub-agentic-access
  summary_line: 25 operations · 16 acting
api_count: 2
apis:
- baseURL: https://dubbing.deepdub.app
  baseurl_source: contract
  description: The Dubbing API from Deepdub — 4 operation(s) for dubbing.
  name: Deepdub Dubbing API
  slug: deepdub-dubbing-api
- baseURL: https://restapi.deepdub.ai/api/v1
  baseurl_source: declared
  description: The Gender Detection API from Deepdub — 2 operation(s) for gender detection.
  name: Deepdub Gender Detection API
  slug: deepdub-gender-detection-api
- baseURL: https://restapi.deepdub.ai/api/v1
  baseurl_source: declared
  description: The Infrastructure API from Deepdub — 2 operation(s) for infrastructure.
  name: Deepdub Infrastructure API
  slug: deepdub-infrastructure-api
- baseURL: https://restapi.deepdub.ai/api/v1
  baseurl_source: declared
  description: The Issues API from Deepdub — 2 operation(s) for issues.
  name: Deepdub Issues API
  slug: deepdub-issues-api
- baseURL: https://restapi.deepdub.ai/api/v1
  baseurl_source: declared
  description: The TTS API from Deepdub — 1 operation(s) for tts.
  name: Deepdub TTS API
  slug: deepdub-tts-api
- baseURL: https://restapi.deepdub.ai/api/v1
  baseurl_source: declared
  description: The Usage API from Deepdub — 2 operation(s) for usage.
  name: Deepdub Usage API
  slug: deepdub-usage-api
- baseURL: https://restapi.deepdub.ai/api/v1
  baseurl_source: declared
  description: The Voice API from Deepdub — 2 operation(s) for voice.
  name: Deepdub Voice API
  slug: deepdub-voice-api
- baseURL: https://dubbing.deepdub.app
  baseurl_source: contract
  description: The Provenance API from Deepdub — 1 operation(s) for provenance.
  name: Deepdub Provenance API
  slug: deepdub-provenance-api
artifact_total: 24
collections:
- collection_type: open
  name: Deepdub Dubbing API
  slug: open-deepdub-dubbing-api
- collection_type: open
  name: Deepdub Dubbing Gender Detection API
  slug: open-deepdub-gender-detection-api
- collection_type: open
  name: Deepdub Dubbing Infrastructure API
  slug: open-deepdub-infrastructure-api
- collection_type: open
  name: Deepdub Dubbing Issues API
  slug: open-deepdub-issues-api
- collection_type: open
  name: Deepdub Dubbing TTS API
  slug: open-deepdub-tts-api
- collection_type: open
  name: Deepdub Dubbing Usage API
  slug: open-deepdub-usage-api
- collection_type: open
  name: Deepdub Dubbing Voice API
  slug: open-deepdub-voice-api
common:
- group: commercial
  href: https://artifacts.apis.io/deepdub/plans/deepdub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepdub-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/deepdub/capabilities/deepdub-capability-edges.yml
  title: Deepdub Business Capability Map
  type: CapabilityMap
  url: capabilities/deepdub-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://deepdub.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.deepdub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deepdub.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.deepdub.ai/api-reference/tts/generate-and-stream-tts-audio
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deepdub.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/deepdub/authentication/deepdub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepdub-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://deepdub.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@deepdub.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepdub-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.deepdub.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.deepdub.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://deepdub.ai/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepdub.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepdub.ai/legal/privacy
- group: build
  href: https://artifacts.apis.io/deepdub/packages/deepdub-packages.yml
  title: ''
  type: Packages
  url: packages/deepdub-packages.yml
- group: build
  href: https://artifacts.apis.io/deepdub/packages/deepdub-packages.yml
  title: ''
  type: SDKs
  url: packages/deepdub-packages.yml
- group: agent
  href: https://artifacts.apis.io/deepdub/mcp/deepdub-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/deepdub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deepdub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/deepdub/agentic-access/deepdub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepdub-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/deepdub/llms/deepdub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepdub-llms.txt
- group: start
  href: https://artifacts.apis.io/deepdub/sandbox/deepdub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/deepdub-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/deepdub/rate-limits/deepdub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepdub-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/deepdub/conventions/deepdub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deepdub-conventions.yml
- group: design
  href: https://artifacts.apis.io/deepdub/errors/deepdub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepdub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/deepdub/data-model/deepdub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepdub-data-model.yml
- group: design
  href: https://artifacts.apis.io/deepdub/conformance/deepdub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepdub-conformance.yml
- group: design
  href: https://artifacts.apis.io/deepdub/lifecycle/deepdub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deepdub-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/deepdub/security/deepdub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepdub-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/deepdub/well-known/deepdub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepdub-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepdub/overlays/deepdub-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deepdub-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deepdub/overlays/deepdub-managed-dub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deepdub-managed-dub-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/deepdub/terms/deepdub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepdub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepdub/privacy/deepdub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepdub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepdub/eligibility/deepdub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepdub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepdub/ai-preferences/deepdub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepdub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepdub/data-license/deepdub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepdub-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepdub-ai/deepdub-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepdub-ai/deepdub-agent-plugin
created: '2026-07-17'
description: 'Deepdub is an AI dubbing, voice-cloning, and text-to-speech company that turns content into natural, emotionally adaptive speech across 100+ languages. Its platform powers media dubbing for studios such as Paramount, Netflix, and Prime Video, real-time AI voice agents (~125ms latency), video localization, live broadcast, and voice cloning. Deepdub exposes a developer platform: a REST Text-to-Speech API (restapi.deepdub.ai) covering TTS generation, a voice bank, gender detection, usage, and issue tracking; a Managed Dubbing API (dubbing.deepdub.app) for end-to-end video dubbing jobs; and a WebSocket streaming API for real-time audio. Authentication is via an x-api-key header, with Python and Node.js SDKs, published OpenAPI specs, and agent files (AGENTS.md, Cursor skill). Deepdub is backed by Insight Partners.'
finops:
- has_sources: true
  method: derived
  name: Deepdub Finops
  primary_unit: ''
  service_category: ''
  slug: deepdub-finops
  template: true
image: https://deepdub.mintlify.app/mintlify-assets/_next/image?url=%2F_mintlify%2Fapi%2Fog%3Fdivision%3DGetting%2BStarted%26title%3DIntroduction%26logoLight%3Dhttps%253A%252F%252Fmintcdn.com%252Fdeepdub%252FYsh6dRbXX3wLTl5X%252Flogo%252Flogo128.png&w=1200&q=100
layout: provider
modified: '2026-07-18'
name: Deepdub
nav: Providers
network: true
overview: 'Deepdub publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Dubbing API, Gender Detection API, Infrastructure API, and 5 more. Tagged areas include Company, Voice, Text-to-Speech, Dubbing, and Localization.


  The Deepdub catalog on APIs.io includes 1 Spectral governance ruleset.


  Deepdub''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, signup flow, and 33 more developer resources.'
plans:
- name: Deepdub Plans Pricing
  plan_count: 0
  slug: deepdub-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Deepdub Rate Limits
  slug: deepdub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Deepdub API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 6
  slug: deepdub-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.36
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 66.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deepdub/deepdub-2026-07-25T211547.png
security:
- kind: authentication
  name: Deepdub Authentication
  slug: deepdub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Deepdub Domain Security
  slug: deepdub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Generate expressive TTS audio with Deepdub
  slug: deepdub-generate-tts
- name: Submit and track a Deepdub dubbing job
  slug: deepdub-submit-dubbing-job
slug: deepdub
tags:
- Company
- Voice
- Text-to-Speech
- Dubbing
- Localization
- Speech Synthesis
- Voice Cloning
- Media
- Artificial Intelligence
- Audio
website: https://deepdub.ai/
---
