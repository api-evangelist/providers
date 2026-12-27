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
  href: https://artifacts.apis.io/inventiva-pharma/hosts/inventiva-pharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inventiva-pharma-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inventivapharma.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://inventivapharma.com/leadership/susan-coles/
- group: auth
  href: https://artifacts.apis.io/inventiva-pharma/security/inventiva-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inventiva-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inventivapharma.com
- group: other
  href: https://artifacts.apis.io/inventiva-pharma/privacy/inventiva-pharma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inventiva-pharma-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: The company website shows a construction page with no developer documentation or API references.
  evidence:
  - status: 200
    url: http://www.inventiva-pharma.com
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Inventiva Pharma develops differentiated treatments for Metabolic dysfunction-associated steatohepatitis (MASH), a progressive liver disease with cardiometabolic implications. Their lead candidate, lanifibranor, has FDA Breakthrough Therapy Designation and is in a global Phase 3 trial, aiming to restore metabolic balance and reduce inflammation and fibrosis. The company focuses on innovative oral therapies to address unmet needs in MASH patients.
layout: provider
modified: '2026-10-26'
name: Inventiva Pharma
nav: Providers
network: true
overview: Inventiva Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, MASH, and Clinical Trials.
random_paper: 18
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inventiva-pharma/inventiva-pharma-2026-11-03T133953.png
security:
- kind: domain-security
  name: Inventiva Pharma Domain Security
  slug: inventiva-pharma-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: inventiva-pharma
tags:
- Company
- Biotechnology
- Pharmaceuticals
- MASH
- Clinical Trials
website: https://inventivapharma.com
---
