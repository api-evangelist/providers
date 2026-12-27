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
- group: other
  href: https://artifacts.apis.io/operative-intelligence/hosts/operative-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/operative-intelligence-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.operativeintelligence.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://operativeintelligence.com/terms
- group: auth
  href: https://artifacts.apis.io/operative-intelligence/security/operative-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operative-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://operativeintelligence.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.operativeintelligence.com
- group: company
  title: ''
  type: About
  url: https://www.operativeintelligence.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.operativeintelligence.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.operativeintelligence.com/privacy
- group: commercial
  href: https://artifacts.apis.io/operative-intelligence/terms/operative-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/operative-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/operative-intelligence/privacy/operative-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/operative-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/operative-intelligence/eligibility/operative-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/operative-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/operative-intelligence/ai-preferences/operative-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/operative-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/operative-intelligence/data-license/operative-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/operative-intelligence-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Homepage and documentation are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.operativeintelligence.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Operative Intelligence provides AI‑powered contact center analytics, delivering real‑time metrics, sentiment analysis, and actionable insights to help C‑suite leaders improve performance, reduce costs, and enhance customer experience across all channels.
image: https://www.operativeintelligence.com/strapi/uploads/OI_OG_67ee3695a6.png
layout: provider
modified: '2026-10-21'
name: Operative Intelligence
nav: Providers
network: true
overview: 'Operative Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Contact Center, and Software-as-a-Service.


  Operative Intelligence''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/operative-intelligence/operative-intelligence-2026-11-03T140700.png
security:
- kind: domain-security
  name: Operative Intelligence Domain Security
  slug: operative-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: operative-intelligence
tags:
- Company
- Artificial Intelligence
- Analytics
- Contact Center
- Software-as-a-Service
website: https://operativeintelligence.com
---
