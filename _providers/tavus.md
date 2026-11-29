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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Tavus Agentic Access
  operation_count: 54
  slug: tavus-agentic-access
  summary_line: 54 operations · 31 acting
api_count: 1
apis:
- description: The Tavus REST API powers personalized video generation and real-time Conversational Video Interface sessions. It exposes endpoints for replicas (Phoenix-4 video and image-to-replica), async video gen
  name: Tavus API
  slug: tavus-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Conversations API from Tavus — 3 operation(s) for conversations.
  name: Tavus Conversations API
  slug: tavus-conversations-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Documents API from Tavus — 3 operation(s) for documents.
  name: Tavus Documents API
  slug: tavus-documents-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Guardrails API from Tavus — 2 operation(s) for guardrails.
  name: Tavus Guardrails API
  slug: tavus-guardrails-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Objectives API from Tavus — 2 operation(s) for objectives.
  name: Tavus Objectives API
  slug: tavus-objectives-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Personas API from Tavus — 2 operation(s) for personas.
  name: Tavus Personas API
  slug: tavus-personas-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Pronunciation Dictionaries API from Tavus — 2 operation(s) for pronunciation dictionaries.
  name: Tavus Pronunciation Dictionaries API
  slug: tavus-pronunciation-dictionaries-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Replacements API from Tavus — 2 operation(s) for replacements.
  name: Tavus Replacements API
  slug: tavus-replacements-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Replicas API from Tavus — 3 operation(s) for replicas.
  name: Tavus Replicas API
  slug: tavus-replicas-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Transcriptions API from Tavus — 2 operation(s) for transcriptions.
  name: Tavus Transcriptions API
  slug: tavus-transcriptions-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Videos API from Tavus — 3 operation(s) for videos.
  name: Tavus Videos API
  slug: tavus-videos-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Voices API from Tavus — 1 operation(s) for voices.
  name: Tavus Voices API
  slug: tavus-voices-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Lip Sync API from Tavus — 2 operation(s) for lip sync.
  name: Tavus Lip Sync API
  slug: tavus-lip-sync-api
artifact_total: 36
collections:
- collection_type: open
  name: Tavus Developer API Collection Conversations API
  slug: open-tavus-conversations-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Documents API
  slug: open-tavus-documents-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Guardrails API
  slug: open-tavus-guardrails-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Lipsync API
  slug: open-tavus-lipsync-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Objectives API
  slug: open-tavus-objectives-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Personas API
  slug: open-tavus-personas-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Pronunciation Dictionaries API
  slug: open-tavus-pronunciation-dictionaries-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Replacements API
  slug: open-tavus-replacements-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Replicas API
  slug: open-tavus-replicas-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Transcriptions API
  slug: open-tavus-transcriptions-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Videos API
  slug: open-tavus-videos-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Voices API
  slug: open-tavus-voices-api
- collection_type: open
  name: Tavus Developer API Collection
  slug: open-tavus
common:
- group: other
  href: https://artifacts.apis.io/tavus/capabilities/tavus-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tavus-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tavus/plans/tavus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tavus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tavus/rate-limits/tavus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tavus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tavus/finops/tavus-finops.yml
  title: ''
  type: FinOps
  url: finops/tavus-finops.yml
- group: agent
  href: https://artifacts.apis.io/tavus/agentic-access/tavus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tavus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tavus/security/tavus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tavus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tavus/security/tavus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tavus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tavus/authentication/tavus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tavus-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tavus.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tavus.io
- group: company
  title: ''
  type: Blog
  url: https://www.tavus.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tavus-Engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tavus.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tavus.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tavus.io/legal/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/heyTavus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tavus
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tavus.io/changelog
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tavus.io/llms.txt
- group: other
  href: https://artifacts.apis.io/tavus/compliance/tavus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tavus-compliance.yml
created: '2026-05-23'
description: Tavus builds the Conversational Video Interface (CVI), an end-to-end pipeline that combines AI behavior with lifelike digital humans for real-time video conversations. The platform lets developers create personal AI replicas from a short video or a single image (Phoenix-4 and image-to-replica), generate async personalized videos, and run real-time conversational sessions backed by configurable personas, custom LLMs, tools, and document knowledge bases. Tavus targets product teams embedding human-like AI into sales, support, healthcare, education, and recruiting experiences, and monetizes through usage-based developer pricing and enterprise contracts.
finops:
- has_sources: true
  method: derived
  name: Tavus Finops
  primary_unit: minute
  service_category: ''
  slug: tavus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tavus.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tavus.io over HTTP.
  name: Tavus MCP Server
  slug: tavus
modified: '2026-05-23'
name: Tavus
nav: Providers
network: true
overview: 'Tavus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Conversations API, Documents API, Guardrails API, and 10 more. Tagged areas include Artificial Intelligence, Generative AI, Video, Conversational AI, and Avatars.


  The Tavus catalog on APIs.io includes 1 Spectral governance ruleset.


  Tavus'' developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 15 more developer resources.'
plans:
- name: Tavus Plans Pricing
  plan_count: 13
  slug: tavus-plans-pricing
- name: Tavus Price Estimates
  plan_count: 0
  slug: tavus-price-estimates
random_paper: 17
rate_limits:
- limit_count: 2
  name: Tavus Rate Limits
  slug: tavus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tavus API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 7
  slug: tavus-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 13.6
    contract_quality: 57.7
    developer_ergonomics: 42.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/tavus/tavus-2026-06-20T194933.png
security:
- kind: authentication
  name: Tavus Authentication
  slug: tavus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tavus Domain Security
  slug: tavus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tavus Trust Center
  slug: tavus-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: tavus
tags:
- Artificial Intelligence
- Generative AI
- Video
- Conversational AI
- Avatars
- Replicas
- Personalization
- Real-Time
- CVI
- Webhook
website: https://www.tavus.io
---
