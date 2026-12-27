---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: /
  baseurl_source: spec
  description: The Jobs API from GimmeText — 3 operation(s) for jobs.
  name: GimmeText Jobs API
  slug: gimmetext-com-jobs-api
- baseURL: /
  baseurl_source: spec
  description: The Uploads API from GimmeText — 1 operation(s) for uploads.
  name: GimmeText Uploads API
  slug: gimmetext-com-uploads-api
- baseURL: /
  baseurl_source: spec
  description: The Usage API from GimmeText — 1 operation(s) for usage.
  name: GimmeText Usage API
  slug: gimmetext-com-usage-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/gimmetext-com/capabilities/gimmetext-com-capability-edges.yml
  title: GimmeText Business Capability Map
  type: CapabilityMap
  url: capabilities/gimmetext-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gimmetext-com/plans/gimmetext-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gimmetext-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gimmetext-com/conventions/gimmetext-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gimmetext-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gimmetext-com/authentication/gimmetext-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gimmetext-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gimmetext-com/conformance/gimmetext-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gimmetext-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gimmetext-com/llms/gimmetext-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gimmetext-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gimmetext-com/well-known/gimmetext-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gimmetext-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gimmetext-com/hosts/gimmetext-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gimmetext-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gimmetext-com/vendors/gimmetext-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gimmetext-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gimmetext.com/terms
- group: start
  title: ''
  type: Login
  url: https://gimmetext.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://gimmetext.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://gimmetext.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/gimmetext-com/security/gimmetext-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gimmetext-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gimmetext.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gimmetext.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gimmetext.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gimmetext.com/privacy
created: '2026-11-10'
description: GimmeText provides a service that turns any audio or video recording into clean, private transcripts using AI models like ChatGPT or Claude. Users can upload files up to 15 free minutes without a credit card, with paid plans offering more hours and privacy guarantees. The platform emphasizes data privacy, deleting uploads after transcription and not training on free‑plan data. It offers integrations with various AI tools and a simple web interface for quick transcription.
image: https://gimmetext.com/og-image.png
layout: provider
modified: '2026-11-10'
name: GimmeText
nav: Providers
network: true
overview: 'GimmeText publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Jobs API, Uploads API, and Usage API. Tagged areas include Artificial Intelligence, Transcription, Audio, Video, and Privacy.


  GimmeText''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, and 13 more developer resources.'
plans:
- name: GimmeText Plans Pricing
  plan_count: 4
  slug: gimmetext-com-plans-pricing
random_paper: 24
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 53.3
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gimmetext-com/gimmetext-com-2026-12-08T212359.png
security:
- kind: authentication
  name: GimmeText Authentication
  slug: gimmetext-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GimmeText Domain Security
  slug: gimmetext-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gimmetext-com
tags:
- Artificial Intelligence
- Transcription
- Audio
- Video
- Privacy
- Software-as-a-Service
website: https://gimmetext.com/
---
