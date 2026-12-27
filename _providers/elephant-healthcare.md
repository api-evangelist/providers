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
  url: https://elephant.healthcare
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elephant-healthcare
- group: operate
  title: ''
  type: Support
  url: https://elephant.healthcare/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.elephant.healthcare/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privacy.elephant.healthcare/software-terms-of-use
- group: build
  href: https://artifacts.apis.io/elephant-healthcare/packages/elephant-healthcare-packages.yml
  title: ''
  type: Packages
  url: packages/elephant-healthcare-packages.yml
- group: agent
  href: https://artifacts.apis.io/elephant-healthcare/llms/elephant-healthcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elephant-healthcare-llms.txt
- group: auth
  href: https://artifacts.apis.io/elephant-healthcare/security/elephant-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elephant-healthcare-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/elephant-healthcare/terms/elephant-healthcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elephant-healthcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elephant-healthcare/privacy/elephant-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elephant-healthcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elephant-healthcare/eligibility/elephant-healthcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elephant-healthcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elephant-healthcare/ai-preferences/elephant-healthcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elephant-healthcare-ai-preferences.yml
created: '2026-07-17'
description: Elephant Healthcare is a global health-technology company, headquartered in the UK, that partners with governments to digitise and strengthen public health systems across Sub-Saharan Africa and South Asia. Its flagship product, ElephantOS, is a mobile- and offline-first electronic health record (EHR) that streamlines clinical workflows for primary and secondary care facilities, serving over 19 million contracted patients across Nigeria, Kenya and Pakistan. The company also builds Elephant Nudge, a clinical co-pilot that guides and rewards quality of care, and Elephant Platform, an emerging AI-driven marketplace that connects clinicians to third-party healthcare software, medical devices and supply-chain partners. Elephant is backed by General Catalyst and Seedcamp. As of July 2026 the company publishes no public developer API, OpenAPI, or developer portal.
image: https://cdn.prod.website-files.com/634ce7df41ee2ce0bc77870b/6790e4fc5141f14989eda4fd_Screenshot%202025-01-22%20at%2013.30.37.png
layout: provider
modified: '2026-07-19'
name: Elephant Healthcare
nav: Providers
network: true
overview: 'Elephant Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Electronic Health Records, and Digital Health.


  Elephant Healthcare''s developer surface includes support and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elephant-healthcare/elephant-healthcare-2026-07-25T213133.png
security:
- kind: domain-security
  name: Elephant Healthcare Domain Security
  slug: elephant-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS
slug: elephant-healthcare
tags:
- Company
- Healthcare
- Health Tech
- Electronic Health Records
- Digital Health
- Public Health
- Africa
- Interoperability
- Primary Care
website: https://elephant.healthcare
---
