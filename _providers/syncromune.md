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
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/syncromune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/syncromune/llms/syncromune-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syncromune-llms.txt
- group: agent
  href: https://artifacts.apis.io/syncromune/well-known/syncromune-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syncromune-well-known.yml
- group: other
  href: https://artifacts.apis.io/syncromune/hosts/syncromune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syncromune-hosts.yml
- group: other
  href: https://artifacts.apis.io/syncromune/vendors/syncromune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syncromune-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syncromune.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syncromune.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/syncromune/security/syncromune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncromune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syncromune.com
coverage:
  checked: '2026-12-18'
  detail: Syncromune provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://syncromune.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Syncromune is a biotechnology company developing an innovative in situ cancer immunotherapy platform. Their Sync‑T therapy aims to synchronize the immune system to recognize and destroy tumors throughout the body. The website provides information on their science, pipeline, clinical trials, publications, and resources for healthcare professionals and investors. Syncromune’s mission is to advance novel treatments for metastatic cancers, with ongoing trials such as LEGION‑100 for metastatic castration‑resistant prostate cancer.
layout: provider
modified: '2026-12-17'
name: Syncromune
nav: Providers
network: true
overview: Syncromune is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Immunotherapy, Cancer, Clinical Trials, and Healthcare.
random_paper: 27
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 6.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Syncromune Domain Security
  slug: syncromune-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syncromune
tags:
- Biotechnology
- Immunotherapy
- Cancer
- Clinical Trials
- Healthcare
website: https://syncromune.com
---
