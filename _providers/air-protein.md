---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Blog
  url: https://www.airprotein.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.airprotein.com
- group: operate
  title: ''
  type: FAQ
  url: https://www.airprotein.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.airprotein.com/contact-us
- group: company
  title: ''
  type: Press
  url: https://www.airprotein.com/press-and-media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airprotein.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airprotein.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/air-protein
- group: auth
  href: https://artifacts.apis.io/air-protein/security/air-protein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-protein-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/air-protein/terms/air-protein-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/air-protein-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/air-protein/privacy/air-protein-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/air-protein-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/air-protein/eligibility/air-protein-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/air-protein-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/air-protein/ai-preferences/air-protein-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/air-protein-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/air-protein/data-license/air-protein-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/air-protein-data-license.yml
created: '2026-07-17'
description: Air Protein is a Bay Area food-technology company producing a nutrient-dense, meat-alternative protein made from elements found in the air. Its carbon-conversion fermentation process — derived from NASA closed-loop life-support research — combines carbon dioxide, oxygen, nitrogen, water and renewable energy with hydrogenotrophic microbes to grow a protein flour, which it then transforms into whole-food "air meat" products. Founded by CEO Dr. Lisa Dyson, the company aims to decouple protein production from land and animal agriculture. Added to the API Evangelist network as a portfolio company of GV; it publishes a marketing site but no developer API surface.
image: https://d172nc0scfm542.cloudfront.net/social/airprotein.jpeg
layout: provider
modified: '2026-10-06'
name: Air Protein
nav: Providers
network: true
overview: 'Air Protein is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Food Technology, Alternative Protein, and Fermentation.


  Air Protein''s developer surface includes engineering blog, FAQ, support, and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air-protein/air-protein-2026-07-25T195411.png
security:
- kind: domain-security
  name: Air Protein Domain Security
  slug: air-protein-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: air-protein
tags:
- Company
- Frontier Tech
- Food Technology
- Alternative Protein
- Fermentation
- Carbon Conversion
- Climate Tech
- Sustainability
website: https://www.airprotein.com
---
