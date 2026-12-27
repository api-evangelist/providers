---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Udio does not currently offer a public API. The documentation states the API is not available.
  name: Udio Public API
  slug: udio-public-api
artifact_total: 6
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.udio.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.udio.com/login
- group: operate
  href: https://artifacts.apis.io/udio/changelog/udio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/udio-changelog.yml
- group: auth
  href: https://artifacts.apis.io/udio/security/udio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/udio-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/udio/llms/udio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/udio-llms.txt
- group: auth
  href: https://artifacts.apis.io/udio/well-known/udio-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/udio-help-security.txt
- group: agent
  href: https://artifacts.apis.io/udio/well-known/udio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/udio-well-known.yml
- group: other
  href: https://artifacts.apis.io/udio/hosts/udio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/udio-hosts.yml
- group: build
  href: https://artifacts.apis.io/udio/integrations/udio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/udio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/udio/vendors/udio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/udio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.udio.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.udio.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.udio.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://help.udio.com/
- group: auth
  href: https://artifacts.apis.io/udio/security/udio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/udio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/udio/security/udio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/udiomusic
- group: company
  title: ''
  type: Website
  url: https://www.udio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.udio.com/blog
- group: commercial
  href: https://artifacts.apis.io/udio/plans/udio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/udio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/udio/rate-limits/udio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/udio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/udio/finops/udio-finops.yml
  title: ''
  type: FinOps
  url: finops/udio-finops.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.udio.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Udio is an AI‑driven music generation platform that lets creators produce, remix, and share original songs with vocal and instrumental tracks in seconds. The web‑based service and mobile apps allow users to customize genre, mood, tempo, and instrumentation using proprietary deep‑learning models. While offering a rich consumer experience, Udio does not provide a public developer API for programmatic access as of December 2026; integrations remain limited to the official web and app front‑ends. The platform emphasizes ease of use, rapid content creation, and high‑quality AI‑generated music for creators, marketers, and developers seeking royalty‑free audio content.
finops:
- has_sources: true
  method: generated
  name: Udio Finops
  primary_unit: ''
  service_category: AI
  slug: udio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/udio.png
layout: provider
modified: '2026-05-08'
name: Udio
nav: Providers
network: true
overview: 'Udio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music Generation, Audio, Generative, and Songs.


  Udio''s developer surface includes pricing, changelog, support, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Udio Plans Pricing
  plan_count: 1
  slug: udio-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Udio Rate Limits
  slug: udio-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 17.9
      score: 21.4
      weight: 0.15
    base: 22.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 23.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/udio/udio-2026-10-11T193058.png
security:
- kind: domain-security
  name: Udio Domain Security
  slug: udio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Udio Vulnerability Disclosure
  slug: udio-vulnerability-disclosure
  summary_line: no policy recorded
slug: udio
tags:
- Artificial Intelligence
- Music Generation
- Audio
- Generative
- Songs
- Music
website: https://www.udio.com/
---
