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
  href: https://artifacts.apis.io/circuit-clinical/hosts/circuit-clinical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circuit-clinical-hosts.yml
- group: other
  href: https://artifacts.apis.io/circuit-clinical/vendors/circuit-clinical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circuit-clinical-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circuitclinical.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://circuitclinical.com/team/
- group: company
  title: ''
  type: Blog
  url: https://circuitclinical.com/blog/
- group: auth
  href: https://artifacts.apis.io/circuit-clinical/security/circuit-clinical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circuit-clinical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://circuitclinical.com
- group: other
  href: https://artifacts.apis.io/circuit-clinical/privacy/circuit-clinical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circuit-clinical-privacy-policy.yml
coverage:
  checked: '2026-10-08'
  detail: No public developer documentation or API specification was found on the company's website.
  evidence:
  - status: 200
    url: https://circuitclinical.com
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Circuit Clinical is an Integrated Research Organization (IRO) that connects physicians, patients, and industry to accelerate clinical research. It offers a physician‑focused, patient‑centric platform to improve trial enrollment, retention, and completion, aiming to make clinical trials more accessible and inclusive across diverse communities.
image: https://www.circuitclinical.com/static/cc-social-495270ae837e5a6a7faabb61896a82a5.png
layout: provider
modified: '2026-10-08'
name: Circuit Clinical
nav: Providers
network: true
overview: 'Circuit Clinical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Trials, Research, and Technology.


  Circuit Clinical''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circuit-clinical/circuit-clinical-2026-11-03T124214.png
security:
- kind: domain-security
  name: Circuit Clinical Domain Security
  slug: circuit-clinical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: circuit-clinical
tags:
- Company
- Healthcare
- Clinical Trials
- Research
- Technology
website: https://circuitclinical.com
---
