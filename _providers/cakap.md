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
  href: https://artifacts.apis.io/cakap/llms/cakap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cakap-llms.txt
- group: other
  href: https://artifacts.apis.io/cakap/hosts/cakap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cakap-hosts.yml
- group: other
  href: https://artifacts.apis.io/cakap/vendors/cakap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cakap-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://cakap.com/kelas-korporasi/leadership/
- group: company
  title: ''
  type: Blog
  url: https://blog.cakap.com/
- group: auth
  href: https://artifacts.apis.io/cakap/security/cakap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cakap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cakap.com/
coverage:
  checked: '2026-10-06'
  detail: Cakap's public website provides human‑readable information but no machine‑readable API specification was discovered.
  evidence:
  - status: 200
    url: https://cakap.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Cakap is an Indonesian ed‑tech platform offering online language learning courses, corporate training, and AI‑driven workflow automation. It provides a mobile app and web portal for English, Mandarin, Japanese, Korean, and other languages, serving students, professionals, and enterprises across Southeast Asia.
image: https://cakap.com/wp-content/uploads/2019/11/Cakap.com-ID-FI.jpg
layout: provider
modified: '2026-10-06'
name: Cakap
nav: Providers
network: true
overview: 'Cakap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Language Learning, Online Education, and Southeast Asia.


  Cakap''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cakap/cakap-2026-11-03T122950.png
security:
- kind: domain-security
  name: Cakap Domain Security
  slug: cakap-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cakap
tags:
- Company
- EdTech
- Language Learning
- Online Education
- Southeast Asia
website: https://cakap.com/
---
