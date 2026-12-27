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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/aleris-no/llms/aleris-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aleris-no-llms.txt
- group: other
  href: https://artifacts.apis.io/aleris-no/hosts/aleris-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aleris-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/aleris-no/vendors/aleris-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aleris-no-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.aleris.no/
- group: company
  title: ''
  type: About
  url: https://www.aleris.no/mer-om-oss/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aleris.no/priser/
- group: company
  title: ''
  type: Newsroom
  url: https://www.aleris.no/mer-om-oss/presse/
- group: operate
  title: ''
  type: Support
  url: https://www.aleris.no/her-finner-du-oss/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aleris.no/personvern/
- group: company
  title: ''
  type: Careers
  url: https://www.aleris.no/mer-om-oss/jobb-hos-aleris/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alerisnorge/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/AlerisNorge
- group: auth
  href: https://artifacts.apis.io/aleris-no/security/aleris-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aleris-no-domain-security.yml
created: '2026-12-09'
description: Aleris (legal entity Aleris Helse AS, org.nr. 943 545 634, Oslo; site publisher Aleris AS) describes itself as Norway's largest private healthcare company, operating private hospitals and medical centres that offer fast access to medical specialists across more than 30 specialist areas without waiting lists, including fertility treatment, cancer care, orthopaedics, dermatology, eye surgery, psychology, health checks, vaccination and occupational health (bedriftshelse), with online booking through its website. No public developer API, documentation or developer portal was found on aleris.no.
image: https://cms.aleris.no/siteassets/aleris-logo.png
layout: provider
modified: '2026-12-09'
name: Aleris
nav: Providers
network: true
overview: 'Aleris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Private Hospitals, Medical Centres, and Fertility.


  Aleris'' developer surface includes pricing, support, YouTube channel, and 10 more developer resources.'
plans:
- name: Aleris Plans Pricing
  plan_count: 0
  slug: aleris-no-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Aleris Rate Limits
  slug: aleris-no-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aleris Domain Security
  slug: aleris-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aleris-no
tags:
- Company
- Healthcare
- Private Hospitals
- Medical Centres
- Fertility
- Occupational Health
- Norway
website: https://www.aleris.no/
---
