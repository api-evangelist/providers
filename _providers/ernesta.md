---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.ernesta.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.ernestarugs.com/ — a different registrable domain (ernesta.com -> ernestarugs.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.ernesta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ernestarugs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ernestarugs.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.ernesta.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ernestarugs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ernestarugs.com/terms-of-use
- group: agent
  href: https://artifacts.apis.io/ernesta/well-known/ernesta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ernesta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ernesta/security/ernesta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ernesta-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ernesta/llms/ernesta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ernesta-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ernesta/terms/ernesta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ernesta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ernesta/privacy/ernesta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ernesta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ernesta/eligibility/ernesta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ernesta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ernesta/ai-preferences/ernesta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ernesta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ernesta/data-license/ernesta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ernesta-data-license.yml
created: '2026-07-17'
description: Ernesta is a direct-to-consumer, custom-sized rug company that lets homeowners and interior-design professionals order high-design rugs made to measure down to the inch. Founded by three Peloton co-founders (John Foley, Hisao Kushi, and Yony Feng) and backed by True Ventures, Addition, and Platform Capital, Ernesta sells online through a Shopify storefront and a growing set of showrooms, and runs a dedicated Trade Program and Trade Portal for designers. Ernesta publishes no public developer API; this API Evangelist profile catalogs the company's consumer and trade web properties plus the discovery, security, and identity signals observable on its public hosts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ernesta.png
layout: provider
modified: '2026-07-19'
name: Ernesta
nav: Providers
network: true
overview: 'Ernesta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Rugs, Homes, and Interior Design.


  Ernesta''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.48
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ernesta/ernesta-2026-07-25T213619.png
security:
- kind: domain-security
  name: Ernesta Domain Security
  slug: ernesta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ernesta
tags:
- Company
- Consumer
- Rugs
- Homes
- Interior Design
- E-Commerce
- Retail
- Direct to Consumer
website: https://www.ernesta.com/
---
