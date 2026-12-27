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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediartx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mediartx.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.mediartx.com/team/
- group: other
  href: https://artifacts.apis.io/mediartherapeutics/hosts/mediartherapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mediartherapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediartherapeutics/vendors/mediartherapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mediartherapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mediartherapeutics/security/mediartherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediartherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediartx.com
coverage:
  checked: '2026-12-15'
  detail: No website or API documentation could be found for Mediartherapeutics.
  evidence:
  - status: DNS error
    url: https://mediartherapeutics.com
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Mediar Therapeutics is a biopharmaceutical company focused on developing novel therapies to halt and reverse fibrotic activity in various organs. The company pioneers approaches that disable the myofibroblast, the key pathogenic cell driving scarring and organ failure. Through clinical studies in fibrosing diseases such as idiopathic pulmonary fibrosis and systemic sclerosis, Mediar aims to bring new treatment options to patients and caregivers, advancing its pipeline of antibody‑engineered programs toward regulatory approval.
image: https://www.mediartx.com/wp-content/uploads/2023/12/home-lab-worker.jpg
layout: provider
modified: '2026-12-15'
name: Mediar Therapeutics
nav: Providers
network: true
overview: Mediar Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Fibrosis, Clinical Trials, and Therapeutics.
random_paper: 3
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mediar Therapeutics Domain Security
  slug: mediartherapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mediartherapeutics
tags:
- Company
- Biopharma
- Fibrosis
- Clinical Trials
- Therapeutics
website: https://mediartx.com
---
