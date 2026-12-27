---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/chorus-sleep/plans/chorus-sleep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chorus-sleep-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chorus-sleep/conformance/chorus-sleep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chorus-sleep-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chorus-sleep/llms/chorus-sleep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chorus-sleep-llms.txt
- group: other
  href: https://artifacts.apis.io/chorus-sleep/hosts/chorus-sleep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chorus-sleep-hosts.yml
- group: other
  href: https://artifacts.apis.io/chorus-sleep/vendors/chorus-sleep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chorus-sleep-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.thesleepreset.com/press
- group: auth
  href: https://artifacts.apis.io/chorus-sleep/security/chorus-sleep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chorus-sleep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chorussleep.com/
- group: company
  title: ''
  type: Blog
  url: https://www.thesleepreset.com/blog
- group: start
  href: https://thesleepreset.com/assessment
  title: ''
  type: GettingStarted
  url: https://thesleepreset.com/assessment?utm_source=OrganicWeb
- group: commercial
  title: ''
  type: Pricing
  url: https://thesleepreset.com/sleep-reset-pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thesleepreset.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thesleepreset.com/tos
- group: company
  title: ''
  type: Blog
  url: https://www.thesleepreset.com/blog
- group: start
  href: https://thesleepreset.com/assessment
  title: ''
  type: GettingStarted
  url: https://thesleepreset.com/assessment?utm_source=OrganicWeb
- group: commercial
  title: ''
  type: Pricing
  url: https://thesleepreset.com/sleep-reset-pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thesleepreset.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thesleepreset.com/tos
coverage:
  checked: '2026-12-14'
  detail: Provider website returns only HTML pages and redirects for spec URLs, with no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contracts.
  evidence:
  - status: 301
    url: https://www.thesleepreset.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Sleep Reset provides a digital sleep clinic that offers personalized treatment for insomnia and obstructive sleep apnea. It delivers at‑home sleep testing, CBT‑I–based therapy, oral appliance and CPAP options, and clinician‑guided coaching through telehealth. The service is aimed at individuals seeking clinically validated, insurance‑eligible sleep care without in‑person visits.
image: https://simplehabit-static.s3.us-west-2.amazonaws.com/sleepResetCoverImage.jpg
layout: provider
modified: '2026-12-13'
name: Chorus Sleep
nav: Providers
network: true
overview: 'Chorus Sleep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sleep Therapy, Digital Health, Telehealth, CBT-I, and Sleep Apnea.


  Chorus Sleep''s developer surface includes engineering blog, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: Chorus Sleep Plans Pricing
  plan_count: 6
  slug: chorus-sleep-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 12.1
      score: 11.9
      weight: 0.15
    base: 20.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chorus Sleep Domain Security
  slug: chorus-sleep-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chorus-sleep
tags:
- Sleep Therapy
- Digital Health
- Telehealth
- CBT-I
- Sleep Apnea
- Insomnia
- Home Sleep Test
- Clinician Services
website: https://www.chorussleep.com/
---
