---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Confrere Agentic Access
  operation_count: 3
  slug: confrere-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: The Room API from Confrere — 2 operation(s) for room.
  name: Confrere Room API
  slug: confrere-room-api
- description: The Token API from Confrere — 1 operation(s) for token.
  name: Confrere Token API
  slug: confrere-token-api
arazzos:
- description: Mint a single-use room URL for a participant, then end the session by invalidating the room.
  name: Confrere — start and end a video session
  slug: confrere-video-session
artifact_total: 10
collections:
- collection_type: open
  name: Room API
  slug: open-confrere-room-api
- collection_type: open
  name: Room Token API
  slug: open-confrere-token-api
common:
- group: other
  href: https://artifacts.apis.io/confrere/capabilities/confrere-capability-edges.yml
  title: Confrere Business Capability Map
  type: CapabilityMap
  url: capabilities/confrere-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/confrere/overlays/confrere-video-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/confrere-video-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://confrere.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.compodium.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.compodium.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.compodium.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://confrere.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://confrere.com/signup
- group: start
  title: ''
  type: Login
  url: https://confrere.com/login
- group: operate
  title: ''
  type: Support
  url: https://confrere.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://confrere.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://confrere.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://confrere.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.confrere.com
- group: auth
  href: https://artifacts.apis.io/confrere/authentication/confrere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/confrere-authentication.yml
- group: design
  href: https://artifacts.apis.io/confrere/conventions/confrere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/confrere-conventions.yml
- group: design
  href: https://artifacts.apis.io/confrere/errors/confrere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/confrere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/confrere/lifecycle/confrere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/confrere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/confrere/conformance/confrere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/confrere-conformance.yml
- group: design
  href: https://artifacts.apis.io/confrere/data-model/confrere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/confrere-data-model.yml
- group: agent
  href: https://artifacts.apis.io/confrere/mcp/confrere-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/confrere-mcp.yml
- group: agent
  href: https://artifacts.apis.io/confrere/llms/confrere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/confrere-llms.txt
- group: agent
  href: https://artifacts.apis.io/confrere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/confrere/arazzo/confrere-video-session.yml
  title: Start and end a video session
  type: Arazzo
  url: arazzo/confrere-video-session.yml
- group: agent
  href: https://artifacts.apis.io/confrere/agentic-access/confrere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/confrere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/confrere/security/confrere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confrere-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/confrere/terms/confrere-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/confrere-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/confrere/privacy/confrere-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/confrere-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/confrere/eligibility/confrere-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/confrere-eligibility.yml
created: '2026-07-17'
description: Confrere is a privacy-first, embeddable video-consultation platform (now a Compodium product) built in the Nordics for healthcare providers, therapists, consultants, tutors, and sales teams who need secure, encrypted video meetings that clients join from any modern browser with no download. Its server-side API mints single-use, one-minute room URLs that redirect a participant into a Confrere video room, and lets integrators invalidate a room or eject a specific user. Reliability is advertised at 99% across more than one million completed meetings. Backed by Point Nine.
image: https://confrere.com/static/images/Thumbnail.webp
layout: provider
modified: '2026-07-18'
name: Confrere
nav: Providers
network: true
overview: 'Confrere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Room API and Token API. Tagged areas include Company, Video, Video Conferencing, Communications, and Healthcare.


  The Confrere catalog on APIs.io includes 1 Spectral governance ruleset.


  Confrere''s developer surface includes documentation, API reference, pricing, signup flow, support, engineering blog, authentication, and 22 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Confrere API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: confrere-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.27
  coverage:
    artifact_dirs: 27
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 45.9
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/confrere/confrere-2026-07-25T210253.png
security:
- kind: authentication
  name: Confrere Authentication
  slug: confrere-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Confrere Domain Security
  slug: confrere-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: Embed a Confrere video call
  slug: confrere-embed-video-call
  url: https://artifacts.apis.io/confrere/skills/confrere-embed-video-call.md
slug: confrere
tags:
- Company
- Video
- Video Conferencing
- Communications
- Healthcare
- Telehealth
- Embeddable
- WebRTC
website: https://confrere.com
---
