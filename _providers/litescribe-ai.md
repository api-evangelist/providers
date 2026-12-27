---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/litescribe-ai/plans/litescribe-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litescribe-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/litescribe-ai/llms/litescribe-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/litescribe-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/litescribe-ai/hosts/litescribe-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/litescribe-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/litescribe-ai/vendors/litescribe-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/litescribe-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://litescribe.ai/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://litescribe.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/litescribe-ai/security/litescribe-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litescribe-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://litescribe.ai/
- group: company
  title: ''
  type: Blog
  url: https://litescribe.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://litescribe.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://litescribe.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://litescribe.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://litescribe.ai/contact/
coverage:
  checked: '2026-11-17'
  detail: API endpoints return 403/401 errors, indicating authentication is required for access.
  evidence:
  - status: 403
    url: https://api.litescribe.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-17'
description: LiteScribe AI provides AI‑powered transcription and translation services for meetings, webinars, and video content. Supporting over 99 languages, it offers real‑time captions, offline transcription, and secure data handling with EU‑based storage. The platform includes desktop, mobile, and browser extensions, integrates with popular collaboration tools, and emphasizes privacy‑first policies for enterprise and individual users.
image: https://litescribe.ai/favicon.ico
layout: provider
modified: '2026-11-17'
name: LiteScribe AI
nav: Providers
network: true
overview: 'LiteScribe AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Transcription, Translation, Collaboration, and Privacy.


  LiteScribe AI''s developer surface includes changelog, engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: LiteScribe AI Plans Pricing
  plan_count: 4
  slug: litescribe-ai-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/litescribe-ai/litescribe-ai-2026-12-08T224931.png
security:
- kind: domain-security
  name: LiteScribe AI Domain Security
  slug: litescribe-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: litescribe-ai
tags:
- Artificial Intelligence
- Transcription
- Translation
- Collaboration
- Privacy
website: https://litescribe.ai/
---
