---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rythmhealth/plans/rythmhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rythmhealth-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rythmhealth/llms/rythmhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rythmhealth-llms.txt
- group: auth
  href: https://artifacts.apis.io/rythmhealth/well-known/rythmhealth-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rythmhealth-support-security.txt
- group: agent
  href: https://artifacts.apis.io/rythmhealth/well-known/rythmhealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rythmhealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/rythmhealth/hosts/rythmhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rythmhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/rythmhealth/vendors/rythmhealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rythmhealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rythmhealth.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.rythmhealth.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.rythmhealth.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rythmhealth.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://rythmhealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RythmHealth
- group: auth
  href: https://artifacts.apis.io/rythmhealth/security/rythmhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rythmhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rythmhealth.com
coverage:
  detail: Rythm Health provides at‑home blood testing services with no public developer API.
  evidence:
  - status: 200
    url: https://rythmhealth.com
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: Rythm Health provides at‑home blood testing services, offering a wide range of biomarker panels for consumers to monitor health from home. The company operates a CLIA‑certified laboratory, delivers results within 48 hours, and supports insurance reimbursement. Their platform includes a user portal for ordering tests, viewing results, and accessing health insights, with HIPAA‑aligned privacy protections and FDA‑cleared devices. Rythm Health serves all 50 U.S. states, offering a money‑back guarantee and HSA/FSA eligibility.
image: https://framer.rythmcdn.com/images/a49xFHAgE4cEQE7C1cUUcL05AE.jpg
layout: provider
modified: '2026-12-18'
name: Rythmhealth
nav: Providers
network: true
overview: 'Rythmhealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, At-Home Testing, Biomarkers, and Lab Services.


  Rythmhealth''s developer surface includes support, signup flow, engineering blog, and 11 more developer resources.'
plans:
- name: Rythmhealth Plans Pricing
  plan_count: 3
  slug: rythmhealth-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 20.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rythmhealth Domain Security
  slug: rythmhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rythmhealth
tags:
- Company
- Health
- At-Home Testing
- Biomarkers
- Lab Services
website: https://rythmhealth.com
---
