---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
api_count: 0
artifact_total: 0
common:
- group: agent
  href: https://artifacts.apis.io/phathom-pharmaceuticals/well-known/phathom-pharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phathom-pharmaceuticals-well-known.yml
- group: other
  href: https://artifacts.apis.io/phathom-pharmaceuticals/hosts/phathom-pharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phathom-pharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/phathom-pharmaceuticals/vendors/phathom-pharmaceuticals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phathom-pharmaceuticals-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.phathompharma.com/our-science/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phathompharma.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phathompharma.com/wp-content/uploads/Privacy-Notice.pdf
- group: operate
  title: ''
  type: Support
  url: https://www.phathompharma.com/contact-us/
coverage:
  checked: '2026-11-30'
  detail: Phathom Pharmaceuticals website provides no public developer API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.phathompharma.com
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Phathom Pharmaceuticals is a biopharmaceutical company focused on developing innovative treatments for gastrointestinal diseases, including acid‑related disorders such as GERD and H. pylori infection. The firm combines cutting‑edge science with a patient‑centric approach, advancing therapies from discovery through clinical trials. Their portfolio includes pipeline candidates, approved products, and a commitment to expanding access and medical information for clinicians and patients alike.
layout: provider
modified: '2026-11-30'
name: Phathom Pharmaceuticals
nav: Providers
network: true
overview: 'Phathom Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Gastroenterology, Clinical Trials, and Innovation.


  Phathom Pharmaceuticals'' developer surface includes documentation, support, and 5 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: phathom-pharmaceuticals
tags:
- Company
- Biopharma
- Gastroenterology
- Clinical Trials
- Innovation
---
