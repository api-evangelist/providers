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
  href: https://artifacts.apis.io/territorium/llms/territorium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/territorium-llms.txt
- group: agent
  href: https://artifacts.apis.io/territorium/well-known/territorium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/territorium-well-known.yml
- group: other
  href: https://artifacts.apis.io/territorium/hosts/territorium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/territorium-hosts.yml
- group: other
  href: https://artifacts.apis.io/territorium/vendors/territorium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/territorium-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://territorium.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://territorium.com/type/blog/
- group: auth
  href: https://artifacts.apis.io/territorium/security/territorium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/territorium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://territorium.com
coverage:
  checked: '2026-12-23'
  detail: No machine‑readable API specification was found on the public website or developer portals.
  evidence:
  - status: 200
    url: https://territorium.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Territorium provides the infrastructure that powers skills‑based talent marketplaces, connecting learning, credentials, and employment opportunities. It offers digital credential wallets, comprehensive learner records, talent marketplace services, AI‑driven job tools, and assessments for higher‑education, K‑12, workforce agencies, and apprenticeships, enabling seamless integration of education and workforce systems.
image: https://territorium.com/wp-content/uploads/2-default_share-img.jpg
layout: provider
modified: '2026-12-23'
name: Territorium
nav: Providers
network: true
overview: 'Territorium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Skills, Talent Marketplace, Credentialing, and Workforce.


  Territorium''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 18.4
      score: 10.4
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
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
    regime: Education & Research
    regime_id: education
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Territorium Domain Security
  slug: territorium-domain-security
  summary_line: TLSv1.3 · DMARC
slug: territorium
tags:
- Education
- Skills
- Talent Marketplace
- Credentialing
- Workforce
website: https://territorium.com
---
