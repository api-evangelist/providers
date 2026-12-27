---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/tubetranscript-io/rate-limits/tubetranscript-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tubetranscript-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tubetranscript-io/plans/tubetranscript-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tubetranscript-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tubetranscript-io/changelog/tubetranscript-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tubetranscript-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tubetranscript-io/authentication/tubetranscript-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tubetranscript-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tubetranscript-io/llms/tubetranscript-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tubetranscript-io-llms.txt
- group: other
  href: https://artifacts.apis.io/tubetranscript-io/hosts/tubetranscript-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tubetranscript-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://tubetranscript.io/sign-in
- group: auth
  href: https://artifacts.apis.io/tubetranscript-io/security/tubetranscript-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tubetranscript-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tubetranscript.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tubetranscript.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://tubetranscript.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://tubetranscript.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://tubetranscript.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tubetranscript.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tubetranscript.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://tubetranscript.io/contact
- group: commercial
  href: https://artifacts.apis.io/tubetranscript-io/terms/tubetranscript-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tubetranscript-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tubetranscript-io/privacy/tubetranscript-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tubetranscript-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tubetranscript-io/eligibility/tubetranscript-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tubetranscript-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tubetranscript-io/ai-preferences/tubetranscript-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tubetranscript-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tubetranscript-io/data-license/tubetranscript-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tubetranscript-io-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.tubetranscript.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: TubeTranscript.io provides a free YouTube transcript generator and related tools, allowing users to paste a YouTube link and instantly obtain the full transcript, subtitles, or timed JSON. The service offers multiple utilities such as timestamp removal, filler‑word cleaning, and transcript splitting for AI prompts, all accessible via a simple web interface and an API for developers.
image: https://tubetranscript.io/opengraph-image.jpg
layout: provider
modified: '2026-10-30'
name: tubetranscript-io
nav: Providers
network: true
overview: 'tubetranscript-io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, YouTube, and Transcript.


  tubetranscript-io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: tubetranscript-io Plans Pricing
  plan_count: 3
  slug: tubetranscript-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: tubetranscript-io Rate Limits
  slug: tubetranscript-io-rate-limits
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
    base: 33.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.0
    catalog_earned_first_party: 24.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 46.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/tubetranscript-io/tubetranscript-io-2026-11-03T145222.png
security:
- kind: authentication
  name: tubetranscript-io Authentication
  slug: tubetranscript-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: tubetranscript-io Domain Security
  slug: tubetranscript-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tubetranscript-io
tags:
- Company
- YouTube
- Transcript
website: https://tubetranscript.io/
---
