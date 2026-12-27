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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Recovery Centers of America provides medically supervised detox and inpatient & outpatient addiction and mental-health treatment across 12 centers. 110+ insurance plans accepted, with admissions avail
  name: Recovery Centers of America API
  slug: recovery-centers-of-america-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/recoverycentersofamerica/llms/recoverycentersofamerica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recoverycentersofamerica-llms.txt
- group: agent
  href: https://artifacts.apis.io/recoverycentersofamerica/well-known/recoverycentersofamerica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recoverycentersofamerica-well-known.yml
- group: other
  href: https://artifacts.apis.io/recoverycentersofamerica/hosts/recoverycentersofamerica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recoverycentersofamerica-hosts.yml
- group: other
  href: https://artifacts.apis.io/recoverycentersofamerica/vendors/recoverycentersofamerica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recoverycentersofamerica-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recoverycentersofamerica.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recoverycentersofamerica.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://recoverycentersofamerica.com/news/rising-workplace-drug-use/
- group: other
  title: ''
  type: Leadership
  url: https://recoverycentersofamerica.com/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://help.recoverycentersofamerica.com/
- group: auth
  href: https://artifacts.apis.io/recoverycentersofamerica/security/recoverycentersofamerica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recoverycentersofamerica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recoverycentersofamerica.com
coverage:
  checked: '2026-12-14'
  detail: Help site provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://help.recoverycentersofamerica.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Recovery Centers of America is a nationwide network of addiction and mental health treatment facilities offering comprehensive, evidence‑based rehabilitation services. With modern rehab centers across the United States, they provide compassionate care for substance use disorders and co‑occurring mental health conditions, serving thousands of patients annually. Their programs include inpatient detox, residential treatment, outpatient counseling, and after‑care support, all designed to promote lasting recovery and improve overall wellbeing.
image: https://recoverycentersofamerica.com/wp-content/uploads/2025/11/Devon-20.png
layout: provider
modified: '2026-12-14'
name: Recovery Centers of America
nav: Providers
network: true
overview: 'Recovery Centers of America is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Addiction Treatment, Mental Health, and Rehabilitation.


  Recovery Centers of America''s developer surface includes documentation and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recovery Centers of America Domain Security
  slug: recoverycentersofamerica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recoverycentersofamerica
tags:
- Company
- Healthcare
- Addiction Treatment
- Mental Health
- Rehabilitation
website: https://recoverycentersofamerica.com
---
