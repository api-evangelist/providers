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
  href: https://artifacts.apis.io/nuritas/hosts/nuritas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuritas-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuritas/vendors/nuritas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuritas-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nuritas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nuritas.com/privacy
- group: auth
  href: https://artifacts.apis.io/nuritas/security/nuritas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuritas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuritas.com
coverage:
  checked: '2026-12-17'
  detail: Nuritas provides peptide discovery services and does not expose a software API.
  evidence:
  - status: 0
    url: https://api.nuritas.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Nuritas is an AI‑driven peptide discovery company that decodes nature’s hidden peptides to create next‑generation health solutions. They offer clinically‑proven peptide ingredients such as PeptiStrong®, PeptiSleep™ and PeptiYouth™ for brands, backed by scientific publications and a proprietary Magnifier technology platform. Nuritas partners with leading consumer brands to develop innovative nutrition and wellness products.
image: https://www.nuritas.com/wp-content/uploads/2022/11/Nuritas-Favicon.png
layout: provider
modified: '2026-12-17'
name: Nuritas
nav: Providers
network: true
overview: Nuritas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Peptides, Health, and Nutrition.
random_paper: 14
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nuritas Domain Security
  slug: nuritas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nuritas
tags:
- Company
- Artificial Intelligence
- Peptides
- Health
- Nutrition
website: https://www.nuritas.com
---
