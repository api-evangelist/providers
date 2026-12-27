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
- group: auth
  href: https://artifacts.apis.io/allswell/security/allswell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allswell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinallswell.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://joinallswell.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://joinallswell.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinallswell.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://joinallswell.com/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://consult.joinallswell.com
- group: operate
  title: ''
  type: Support
  url: mailto:hello@joinallswell.com
- group: other
  href: https://artifacts.apis.io/allswell/privacy/allswell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allswell-privacy-policy.yml
created: '2026-07-17'
description: Allswell is an online mental health platform providing virtual, trauma-informed therapy for the LGBTQ+ community. Licensed therapists with master's degrees in social work, counseling, or marriage and family therapy deliver individual telehealth sessions alongside peer support groups and skills-building resources, covering trauma, anxiety, depression, identity exploration, and relationship dynamics. Allswell serves clients in Maryland, DC, and Virginia, accepting Medicaid and major insurance plans as well as cash-pay. Backed by Techstars, it is tracked in the API Evangelist network as a company profile; it publishes no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allswell.png
layout: provider
modified: '2026-07-17'
name: Allswell
nav: Providers
network: true
overview: 'Allswell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Mental Health, Telehealth, and Therapy.


  Allswell''s developer surface includes pricing, engineering blog, getting-started guide, signup flow, support, and 4 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allswell/allswell-2026-07-25T195719.png
security:
- kind: domain-security
  name: Allswell Domain Security
  slug: allswell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allswell
tags:
- Company
- Health
- Mental Health
- Telehealth
- Therapy
- LGBTQ+
- Healthcare
website: https://joinallswell.com/
---
