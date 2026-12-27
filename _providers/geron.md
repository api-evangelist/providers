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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/geron/llms/geron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geron-llms.txt
- group: agent
  href: https://artifacts.apis.io/geron/well-known/geron-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geron-well-known.yml
- group: other
  href: https://artifacts.apis.io/geron/hosts/geron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geron-hosts.yml
- group: other
  href: https://artifacts.apis.io/geron/vendors/geron-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geron-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geron.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.geron.com/Login.jsp?serviceurl=%2Fapp%2F747091058%2FHomePage.do
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geron.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.geron.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.geron.com/about-geron/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://help.geron.com/
- group: auth
  href: https://artifacts.apis.io/geron/security/geron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geron.com/
- group: commercial
  href: https://artifacts.apis.io/geron/terms/geron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geron/privacy/geron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geron-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/geron/data-license/geron-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/geron-data-license.yml
created: '2026-10-26'
description: Geron is a hematology biopharmaceutical company focused on creating more meaningful moments for people living with blood cancer. It develops innovative therapies targeting cancer stem cells, aiming to improve outcomes for patients with acute myeloid leukemia and other blood disorders. Geron engages in research, clinical trials, and collaborations to advance its pipeline and bring novel treatments to market, striving to make a lasting impact on patients' lives.
image: https://www.geron.com/wp-content/uploads/geron-masthead-about-responsibility-desktop-e1788180569949.jpg
layout: provider
modified: '2026-10-26'
name: Geron
nav: Providers
network: true
overview: 'Geron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Hematology, Oncology, and Therapeutics.


  Geron''s developer surface includes support, documentation, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 14.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geron/geron-2026-11-03T132637.png
security:
- kind: domain-security
  name: Geron Domain Security
  slug: geron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geron
tags:
- Company
- Biopharma
- Hematology
- Oncology
- Therapeutics
website: https://www.geron.com/
---
