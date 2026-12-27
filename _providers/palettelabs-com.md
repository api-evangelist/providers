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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://palettelabs.com/security
- group: agent
  href: https://artifacts.apis.io/palettelabs-com/llms/palettelabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palettelabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/palettelabs-com/hosts/palettelabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/palettelabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/palettelabs-com/vendors/palettelabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/palettelabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palettelabs.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://palettelabs.com/signup
- group: auth
  title: ''
  type: Security
  url: https://palettelabs.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palettelabs.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/palettelabs-com/security/palettelabs-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/palettelabs-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/palettelabs-com/security/palettelabs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/palettelabs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/palettelabs-com/security/palettelabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palettelabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://palettelabs.com/
- group: commercial
  href: https://artifacts.apis.io/palettelabs-com/terms/palettelabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palettelabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palettelabs-com/privacy/palettelabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palettelabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/palettelabs-com/eligibility/palettelabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palettelabs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/palettelabs-com/ai-preferences/palettelabs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/palettelabs-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/palettelabs-com/data-license/palettelabs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palettelabs-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://palettelabs.com/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Palette 2, operating as Palette, is a multimodal content creation platform that lets users generate, edit, and storyboard media across formats such as text, images, video, and audio. The service provides a unified canvas for marketing, education, entertainment, and brand storytelling, leveraging AI-driven tools to accelerate production and ensure consistency across audiences.
image: https://palettelabs.com/media/palette-homepage-og.jpg
layout: provider
modified: '2026-10-24'
name: Palette 2
nav: Providers
network: true
overview: 'Palette 2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Media, Content Creation, and Platform.


  Palette 2''s developer surface includes signup flow and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palettelabs-com/palettelabs-com-2026-11-03T140905.png
security:
- kind: domain-security
  name: Palette 2 Domain Security
  slug: palettelabs-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Palette 2 Vulnerability Disclosure
  slug: palettelabs-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Palette 2 Trust Center
  slug: palettelabs-com-trust-center
  summary_line: trust center published
slug: palettelabs-com
tags:
- Company
- Artificial Intelligence
- Media
- Content Creation
- Platform
website: https://palettelabs.com/
---
