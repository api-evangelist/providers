---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://justicetext.com
- group: company
  title: ''
  type: Blog
  url: https://justicetext.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://justicetext.com/how-to
- group: start
  title: ''
  type: SignUp
  url: https://justicetext.com/interest-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justicetext.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justicetext.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/justicetext/security/justicetext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justicetext-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/justicetext/llms/justicetext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justicetext-llms.txt
- group: commercial
  href: https://artifacts.apis.io/justicetext/terms/justicetext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/justicetext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/justicetext/privacy/justicetext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/justicetext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/justicetext/eligibility/justicetext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/justicetext-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/justicetext/ai-preferences/justicetext-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/justicetext-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/justicetext/data-license/justicetext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/justicetext-data-license.yml
created: '2026-07-17'
description: JusticeText is an AI-powered discovery and evidence-review platform built for public defenders and criminal defense attorneys. It transcribes and translates audio and video evidence (body-worn camera, dashcam, jail calls, and courtroom proceedings) in more than 100 languages, syncs multiple camera angles into unified timelines, generates AI summaries of lengthy materials, and produces court-ready exhibits with clipping, redaction, and closed captioning. Its MirandaAI assistant surfaces connections across discovery, builds timelines, and flags inconsistencies. JusticeText is backed by 500 Global and Bloomberg Beta. This API Evangelist profile was enriched from the provider's public web surface; JusticeText ships a web application but does not currently publish a public developer API or OpenAPI specification.
image: https://cdn.prod.website-files.com/69cc15cce0d59a109f3c0432/6a10047ad0be4a9644fec52c_Justice_Op.jpg
layout: provider
modified: '2026-07-19'
name: JusticeText
nav: Providers
network: true
overview: 'JusticeText is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Criminal Justice, and Evidence Management.


  JusticeText''s developer surface includes engineering blog, getting-started guide, signup flow, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justicetext/justicetext-2026-07-25T223338.png
security:
- kind: domain-security
  name: JusticeText Domain Security
  slug: justicetext-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: justicetext
tags:
- Company
- Legal
- Legal Tech
- Criminal Justice
- Evidence Management
- Transcription
- Artificial Intelligence
- Public Defenders
website: https://justicetext.com
---
