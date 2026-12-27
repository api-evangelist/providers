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
- group: other
  href: https://artifacts.apis.io/conbody/hosts/conbody-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conbody-hosts.yml
- group: other
  href: https://artifacts.apis.io/conbody/vendors/conbody-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conbody-vendors.yml
- group: auth
  href: https://artifacts.apis.io/conbody/security/conbody-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conbody-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conbody.com
- group: operate
  title: ''
  type: ContactUs
  url: https://conbody.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conbody.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/conbody/privacy/conbody-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conbody-privacy-policy.yml
coverage:
  checked: '2026-10-10'
  detail: Conbody's website provides fitness class information but no developer program or API documentation.
  evidence:
  - status: 200
    url: https://conbody.com
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Conbody offers prison‑style fitness classes in New York City, founded by Coss Marte while incarcerated. The program uses bodyweight workouts in a 9×6 cell‑like setting, emphasizing discipline and community. Since 2014, CONBODY provides classes, personal training, and a documentary about its origins, aiming to transform lives through rigorous, machine‑free exercise.
image: https://conbody.com/wp-content/themes/conbody/redesign/assets/coss-class.jpg
layout: provider
modified: '2026-10-10'
name: Conbody
nav: Providers
network: true
overview: Conbody is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Health, Community, NYC, and Bodyweight.
random_paper: 30
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conbody/conbody-2026-11-03T125035.png
security:
- kind: domain-security
  name: Conbody Domain Security
  slug: conbody-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conbody
tags:
- Fitness
- Health
- Community
- NYC
- Bodyweight
website: https://conbody.com
---
