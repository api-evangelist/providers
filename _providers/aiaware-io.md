---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Check text, images, video and audio for AI generation via the AI Aware Detection API.
  name: Detection API
  slug: detection-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aiaware-io/plans/aiaware-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiaware-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aiaware-io/hosts/aiaware-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiaware-io-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AIAware
- group: auth
  href: https://artifacts.apis.io/aiaware-io/security/aiaware-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiaware-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiaware.io
- group: docs
  title: ''
  type: Documentation
  url: https://aidetector.aiaware.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://aiaware.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiaware.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiaware.io/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://aiaware.io/ai-aware-blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://aiaware.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: AI Aware provides AI detection services for text, images, video, and audio, offering tools to identify AI‑generated content and deepfakes. Their platform includes a public Detection API, a suite of product detectors, and the RouteAware AI gateway for enterprise integration. The company serves sectors such as cybersecurity, finance, legal, recruitment, publishing, and education, offering free trials and flexible pricing plans.
image: https://aiaware.io/wp-content/uploads/2026/11/web-image-6-opt.webp
layout: provider
modified: '2026-11-21'
name: AI Aware
nav: Providers
network: true
overview: 'AI Aware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Detection, Text Detection, Image Detection, Deepfake Detection, and Audio Detection.


  AI Aware''s developer surface includes documentation, pricing, engineering blog, and 7 more developer resources.'
plans:
- name: AI Aware Plans Pricing
  plan_count: 5
  slug: aiaware-io-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 17.9
      score: 8.2
      weight: 0.15
    base: 19.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiaware-io/aiaware-io-2026-12-08T092046.png
security:
- kind: domain-security
  name: AI Aware Domain Security
  slug: aiaware-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiaware-io
tags:
- AI Detection
- Text Detection
- Image Detection
- Deepfake Detection
- Audio Detection
- Cybersecurity
- Financial Services
- Legal
website: https://aiaware.io
---
