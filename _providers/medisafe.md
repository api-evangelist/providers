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
  href: https://artifacts.apis.io/medisafe/hosts/medisafe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medisafe-hosts.yml
- group: other
  href: https://artifacts.apis.io/medisafe/vendors/medisafe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medisafe-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medisafe.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medisafe.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medisafe
- group: auth
  href: https://artifacts.apis.io/medisafe/security/medisafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medisafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medisafe.com/
coverage:
  checked: '2026-12-15'
  detail: Medisafe website provides no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API contract despite having a developer‑oriented site.
  evidence:
  - status: 404
    url: https://medisafe.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: MediSafe provides a patient engagement platform for pharmaceutical companies, providers, and patients. Their digital solution helps brands activate patients, improve medication adherence, and scale support across therapies, leveraging data-driven insights and AI principles. The platform reports outcomes such as increased therapy persistence, reduced claim events, and higher adherence rates, serving over 13 million patients across 150+ countries.
image: https://cdn.prod.website-files.com/69dd01d11155d4fd598b7d08/69e9afef6351a803d531f763_bfd74846555d126ccd0eb4b4a5c637bb_MDS-26-OG-Home.webp
layout: provider
modified: '2026-12-15'
name: MediSafe
nav: Providers
network: true
overview: MediSafe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Patient Engagement, Pharma, Digital Health, Medication Adherence, and Provider Tools.
random_paper: 30
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MediSafe Domain Security
  slug: medisafe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: medisafe
tags:
- Patient Engagement
- Pharma
- Digital Health
- Medication Adherence
- Provider Tools
- Therapeutic Areas
website: https://medisafe.com/
---
