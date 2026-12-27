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
api_count: 1
apis:
- description: Provides BaZi chart generation and related astrology services.
  name: Auspice Oracle API
  slug: auspice-oracle-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/auspiceoracle-com/llms/auspiceoracle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auspiceoracle-com-llms.txt
- group: other
  href: https://artifacts.apis.io/auspiceoracle-com/hosts/auspiceoracle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auspiceoracle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/auspiceoracle-com/vendors/auspiceoracle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auspiceoracle-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auspiceoracle.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://auspiceoracle.com/zh/content/ten-gods/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auspiceoracle.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://auspiceoracle.com/en/news
- group: start
  title: ''
  type: Login
  url: https://auspiceoracle.com/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Shann5
- group: auth
  href: https://artifacts.apis.io/auspiceoracle-com/security/auspiceoracle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auspiceoracle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auspiceoracle.com/
- group: commercial
  href: https://artifacts.apis.io/auspiceoracle-com/terms/auspiceoracle-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auspiceoracle-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auspiceoracle-com/privacy/auspiceoracle-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auspiceoracle-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auspiceoracle-com/eligibility/auspiceoracle-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auspiceoracle-com-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://auspiceoracle.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Aus​pice Oracle provides a free BaZi (Chinese birth chart) service that helps users gain self‑knowledge through classical Chinese philosophy. The platform offers chart generation, compatibility analysis, and detailed explanations of the five elements, day master, and other astrological concepts. Users can explore content in English and Chinese, access FAQs, privacy policies, and terms, and sign in to save their charts. The service emphasizes personal reflection rather than prediction, blending ancient wisdom with modern web experience.
image: https://auspiceoracle.com/en/opengraph-image?660f84c60cde8d37
layout: provider
modified: '2026-11-02'
name: Auspice Oracle
nav: Providers
network: true
overview: 'Auspice Oracle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Chinese Philosophy, BA ZI, Self-Reflection, and Company.


  Auspice Oracle''s developer surface includes support and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auspiceoracle-com/auspiceoracle-com-2026-12-08T193327.png
security:
- kind: domain-security
  name: Auspice Oracle Domain Security
  slug: auspiceoracle-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: auspiceoracle-com
tags:
- Astrology
- Chinese Philosophy
- BA ZI
- Self-Reflection
- Company
website: https://auspiceoracle.com/
---
