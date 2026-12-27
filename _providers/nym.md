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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://nym.health/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.nym.health/rss.xml
- group: company
  title: ''
  type: Website
  url: https://nym.health/
- group: company
  title: ''
  type: Blog
  url: https://blog.nym.health/
- group: operate
  title: ''
  type: Support
  url: https://nym.health/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nym.health/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nym.health/terms-conditions/
- group: auth
  href: https://artifacts.apis.io/nym/security/nym-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nym-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nym/llms/nym-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nym-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nym/terms/nym-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nym-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nym/privacy/nym-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nym-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nym/eligibility/nym-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nym-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nym/ai-preferences/nym-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nym-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nym/data-license/nym-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nym-data-license.yml
created: '2026-07-17'
description: Nym is a healthcare technology company providing autonomous medical coding for health systems, hospitals, and physician groups. Its proprietary Clinical Language Understanding (CLU) engine reads clinical documentation and assigns accurate medical codes (ICD-10, CPT, and E/M) without human intervention, combining machine reading with transparent, rules-based coding logic rather than generic natural language processing. Nym automates revenue cycle management to reduce coding costs, accelerate billing, and improve charge capture across 400+ US healthcare facilities, and is used by health systems including OSF, Ochsner Health, Inova, and Henry Ford. Backed by Bessemer Venture Partners and Lightspeed Venture Partners. Nym does not currently publish a public developer API, SDK, or developer portal.
image: https://nym.health/wp-content/uploads/2022/11/Linkedin-7.jpg
layout: provider
modified: '2026-10-06'
name: Nym
nav: Providers
network: true
overview: 'Nym is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Medical Coding, and Revenue Cycle Management.


  Nym''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nym/nym-2026-08-07T185829.png
security:
- kind: domain-security
  name: Nym Domain Security
  slug: nym-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nym
tags:
- Company
- Artificial Intelligence
- Healthcare
- Medical Coding
- Revenue Cycle Management
- Health IT
- Clinical NLP
website: https://nym.health/
---
