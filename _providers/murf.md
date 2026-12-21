---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Murf Agentic Access
  operation_count: 14
  slug: murf-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_auth API from Murf — 1 operation(s) for subpackage_auth.
  name: Murf Subpackage Auth API
  slug: murf-subpackage-auth-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_dubbing.subpackage_dubbing/jobs API from Murf — 3 operation(s) for subpackage_dubbing.subpackage_dubbing/jobs.
  name: Murf subpackage_dubbing.subpackage_dubbing/jobs API
  slug: murf-subpackage-dubbing-subpackage-dubbing-jobs-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_dubbing.subpackage_dubbing/languages API from Murf — 2 operation(s) for subpackage_dubbing.subpackage_dubbing/languages.
  name: Murf Subpackage Dubbing.subpackage Dubbing/languages API
  slug: murf-subpackage-dubbing-subpackage-dubbing-languages-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_dubbing.subpackage_dubbing/projects API from Murf — 3 operation(s) for subpackage_dubbing.subpackage_dubbing/projects.
  name: Murf Subpackage Dubbing.subpackage Dubbing/projects API
  slug: murf-subpackage-dubbing-subpackage-dubbing-projects-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_text API from Murf — 1 operation(s) for subpackage_text.
  name: Murf Subpackage Text API
  slug: murf-subpackage-text-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_textToSpeech API from Murf — 3 operation(s) for subpackage_texttospeech.
  name: Murf Subpackage Text To Speech API
  slug: murf-subpackage-texttospeech-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_voiceChanger API from Murf — 1 operation(s) for subpackage_voicechanger.
  name: Murf Subpackage Voice Changer API
  slug: murf-subpackage-voicechanger-api
artifact_total: 22
collections:
- collection_type: open
  name: API Reference subpackage_auth API
  slug: open-murf-subpackage-auth-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_dubbing.subpackage_dubbing/jobs API
  slug: open-murf-subpackage-dubbing-subpackage-dubbing-jobs-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_dubbing.subpackage_dubbing/languages API
  slug: open-murf-subpackage-dubbing-subpackage-dubbing-languages-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_dubbing.subpackage_dubbing/projects API
  slug: open-murf-subpackage-dubbing-subpackage-dubbing-projects-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_text API
  slug: open-murf-subpackage-text-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_textToSpeech API
  slug: open-murf-subpackage-texttospeech-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_voiceChanger API
  slug: open-murf-subpackage-voicechanger-api
- collection_type: open
  name: API Reference
  slug: open-murf
common:
- group: other
  href: https://artifacts.apis.io/murf/capabilities/murf-capability-edges.yml
  title: Murf Business Capability Map
  type: CapabilityMap
  url: capabilities/murf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/murf/agentic-access/murf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/murf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/murf/security/murf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/murf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/murf/security/murf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murf-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/murf-ai
- group: company
  title: ''
  type: Website
  url: https://murf.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://murf.ai/api/docs/introduction/overview
- group: docs
  href: https://artifacts.apis.io/murf/openapi/_original/murf-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/murf-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/murf/plans/murf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/murf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/murf/rate-limits/murf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/murf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/murf/finops/murf-finops.yml
  title: ''
  type: FinOps
  url: finops/murf-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://murf.ai/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://murf.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://murf.ai/blog
- group: other
  href: https://artifacts.apis.io/murf/compliance/murf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/murf-compliance.yml
created: '2026-05-08'
description: Murf is an AI voice generation platform offering studio-quality voiceovers in 20+ languages with 130+ voices. Public APIs include Falcon TTS (ultra-fast streaming), Text-to-Speech Gen 2 (studio quality), Dubbing, Voice Changer, Translation, and Voice Isolator. The Murf API is REST-based at https://api.murf.ai with regional alternatives (us-east, us-west, in, global). OpenAPI 3.1 published.
finops:
- has_sources: true
  method: generated
  name: Murf Finops
  primary_unit: ''
  service_category: AI
  slug: murf-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/murf.png
layout: provider
modified: '2026-05-19'
name: Murf
nav: Providers
network: true
overview: 'Murf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Subpackage Auth API, subpackage_dubbing.subpackage_dubbing/jobs API, Subpackage Dubbing.subpackage Dubbing/languages API, and 4 more. Tagged areas include Artificial Intelligence, Voice, Text-to-Speech, Voiceover, and Dubbing.


  The Murf catalog on APIs.io includes 1 Spectral governance ruleset.


  Murf''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Murf Plans Pricing
  plan_count: 3
  slug: murf-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Murf Rate Limits
  slug: murf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Murf API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: murf-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 17.9
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 49.5
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/murf/murf-2026-06-20T185902.png
security:
- kind: domain-security
  name: Murf Domain Security
  slug: murf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Murf Trust Center
  slug: murf-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, FIPS 140
slug: murf
tags:
- Artificial Intelligence
- Voice
- Text-to-Speech
- Voiceover
- Dubbing
- Audio
- Real-Time
website: https://murf.ai/
---
