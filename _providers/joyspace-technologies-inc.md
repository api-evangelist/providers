---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatically uploading and processing video, managing templates/branding/output settings, retrieving results, and accessing analytics. Bearer API-key authentication with signed webhoo
  name: JoySpace Video Transformation API
  slug: joyspace-video-transformation-api
artifact_total: 5
asyncapis:
- description: ''
  name: Joyspace Technologies Inc Webhooks
  slug: joyspace-technologies-inc-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/joyspace-technologies-inc/security/joyspace-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joyspace-technologies-inc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/joyspace-technologies-inc/plans/joyspace-technologies-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joyspace-technologies-inc-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://joyspace.ai
- group: docs
  title: ''
  type: Documentation
  url: https://joyspace.ai/enterprise/api
- group: docs
  title: ''
  type: APIReference
  url: https://joyspace.ai/enterprise/api
- group: commercial
  title: ''
  type: Pricing
  url: https://joyspace.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.joyspace.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joyspace.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joyspace.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://joyspace.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://joyspace.ai/feedback
- group: auth
  href: https://artifacts.apis.io/joyspace-technologies-inc/authentication/joyspace-technologies-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joyspace-technologies-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/joyspace-technologies-inc/asyncapi/joyspace-technologies-inc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/joyspace-technologies-inc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/joyspace-technologies-inc/conventions/joyspace-technologies-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/joyspace-technologies-inc-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/joyspace-technologies-inc/terms/joyspace-technologies-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joyspace-technologies-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joyspace-technologies-inc/privacy/joyspace-technologies-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joyspace-technologies-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joyspace-technologies-inc/eligibility/joyspace-technologies-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joyspace-technologies-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/joyspace-technologies-inc/ai-preferences/joyspace-technologies-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/joyspace-technologies-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/joyspace-technologies-inc/data-license/joyspace-technologies-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/joyspace-technologies-inc-data-license.yml
created: '2026-07-17'
description: JoySpace Technologies, Inc. (Joyspace) operates an enterprise AI video transformation platform that turns long-form video into viral short clips, captions in 99+ languages, and repurposed content at scale for B2B marketing, sales, podcast, agency, and executive-branding teams. It combines AI clip generation, agentic video-processing workflows, and multimodal semantic search across large video archives, processing 10,000+ videos monthly on enterprise-grade infrastructure. Joyspace exposes a REST API (POST /api/v1/videos/process) secured with Bearer API keys, signed webhooks with automatic retry, and cloud-storage connectors for AWS S3, Google Cloud Storage, Azure Blob Storage, Cloudflare R2, and Dropbox Business. The company is a 500 Global portfolio company.
image: https://joyspace-ai.b-cdn.net/images/ogImage.png
layout: provider
modified: '2026-07-19'
name: JoySpace Technologies
nav: Providers
network: true
overview: 'JoySpace Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Video Processing, and Content Creation.


  The JoySpace Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  JoySpace Technologies'' developer surface includes documentation, API reference, pricing, signup flow, engineering blog, support, authentication, and 12 more developer resources.'
plans:
- name: JoySpace Technologies Plans Pricing
  plan_count: 0
  slug: joyspace-technologies-inc-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 33.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 33.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joyspace-technologies-inc/joyspace-technologies-inc-2026-07-25T223249.png
security:
- kind: authentication
  name: JoySpace Technologies Authentication
  slug: joyspace-technologies-inc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JoySpace Technologies Domain Security
  slug: joyspace-technologies-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: joyspace-technologies-inc
tags:
- Company
- Video
- Artificial Intelligence
- Video Processing
- Content Creation
- Media
- Webhook
- Enterprise
website: https://joyspace.ai
---
