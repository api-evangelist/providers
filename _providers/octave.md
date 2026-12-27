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
  type: Blog
  url: https://www.findoctave.com/blog
- group: company
  title: ''
  type: Website
  url: https://findoctave.com
- group: company
  title: ''
  type: Blog
  url: https://blog.findoctave.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.findoctave.com/insurance
- group: operate
  title: ''
  type: Support
  url: https://www.findoctave.com/contact
- group: start
  title: ''
  type: Login
  url: https://my.findoctave.com/portal
- group: agent
  href: https://artifacts.apis.io/octave/llms/octave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octave-llms.txt
- group: auth
  href: https://artifacts.apis.io/octave/security/octave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octave-domain-security.yml
created: '2026-07-17'
description: Octave (Octave Online Therapy) is a modern behavioral and mental health company providing personalized, evidence-based therapy — individual, couples, and family therapy, plus Dialectical Behavior Therapy (DBT) and specialized Centers of Excellence for perinatal/postpartum mental health, LGBTQIA+ (queer resiliency), trauma, and women's emotional health. Care is delivered virtually and in-person across 20+ U.S. states, with in-network insurance coverage, a therapy cost calculator, therapist matching, and a secure client portal. Octave is a portfolio company of Obvious Ventures. Octave publishes no public developer API; this API Evangelist profile captures the company's public web surface, a provider-published llms.txt, and its domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octave.png
layout: provider
modified: '2026-10-06'
name: Octave
nav: Providers
network: true
overview: 'Octave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Mental Health, Therapy, and Healthcare.


  Octave''s developer surface includes engineering blog, pricing, support, and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/octave/octave-2026-08-07T185939.png
security:
- kind: domain-security
  name: Octave Domain Security
  slug: octave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: octave
tags:
- Company
- Health
- Mental Health
- Therapy
- Healthcare
- Telehealth
- Behavioral Health
- Wellness
website: https://findoctave.com
---
