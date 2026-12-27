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
  type: BlogRSS
  url: https://blog.scoutbee.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/scoutbee/security/scoutbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoutbee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scoutbee.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.scoutbee.com/
- group: operate
  title: ''
  type: Support
  url: https://www.scoutbee.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scoutbee.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scoutbee.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.scoutbee.com/suppliers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scoutbee/
- group: commercial
  href: https://artifacts.apis.io/scoutbee/terms/scoutbee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scoutbee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scoutbee/privacy/scoutbee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scoutbee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scoutbee/eligibility/scoutbee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scoutbee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scoutbee/ai-preferences/scoutbee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scoutbee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scoutbee/data-license/scoutbee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scoutbee-data-license.yml
created: '2026-07-17'
description: Scoutbee is an AI-powered supplier discovery and procurement intelligence platform that helps enterprise buyers instantly find, vet, and connect with trusted suppliers. Founded in 2015 in Berlin, Germany, Scoutbee uses large language models, knowledge-graph technology, and a global supplier network to power supplier discovery, sourcing project execution (Streamline), and a centralized supplier data foundation (DeepSee), surfaced through the Scoutbee Intelligence Platform. Its AI gives procurement, sourcing, and category-management teams recommendations for suppliers matched on qualifications, risk, certifications, sustainability, diversity, cost, and experience. Scoutbee integrates with SAP Ariba guided sourcing and, following its October 2025 acquisition by Coupa, is being embedded into the Coupa Supplier Portal. Scoutbee does not currently publish a public developer API or documentation portal; this profile captures its public identity and web surface.
image: https://www.scoutbee.com/logos/scoutbee_coupa_co_color.svg
layout: provider
modified: '2026-10-06'
name: Scoutbee
nav: Providers
network: true
overview: 'Scoutbee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Procurement, Supplier Discovery, and Supply Chain.


  Scoutbee''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scoutbee/scoutbee-2026-09-02T154558.png
security:
- kind: domain-security
  name: Scoutbee Domain Security
  slug: scoutbee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scoutbee
tags:
- Company
- Ai Enterprise Software
- Procurement
- Supplier Discovery
- Supply Chain
- Sourcing
- Artificial Intelligence
- Enterprise Software
website: https://www.scoutbee.com/
---
