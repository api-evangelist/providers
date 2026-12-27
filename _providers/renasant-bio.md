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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Renasant Bio (no public machine‑readable spec discovered).
  name: Renasant Bio API
  slug: renasant-bio-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/renasant-bio/llms/renasant-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renasant-bio-llms.txt
- group: agent
  href: https://artifacts.apis.io/renasant-bio/well-known/renasant-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/renasant-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/renasant-bio/hosts/renasant-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renasant-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/renasant-bio/vendors/renasant-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/renasant-bio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renasantbio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renasantbio.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/renasant-bio/security/renasant-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renasant-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.renasantbio.com/
coverage:
  checked: '2026-12-20'
  detail: Renasant Bio is a biotechnology company with no public API surface.
  evidence:
  - status: 200
    url: https://www.renasantbio.com/
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Renasant Bio is a biotechnology company focused on developing small‑molecule correctors and potentiators to treat autosomal dominant polycystic kidney disease (ADPKD). The firm aims to halt disease progression by restoring polycystin function, offering a disease‑modifying approach where none exists. It engages with investors, scientific advisors, and partners to advance its pipeline and bring novel therapies to patients.
layout: provider
modified: '2026-12-20'
name: Renasant Bio
nav: Providers
network: true
overview: Renasant Bio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Kidney Disease, Small Molecule Therapeutics, Autosomal Dominant Polycystic Kidney Disease, and Therapeutics.
random_paper: 19
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Renasant Bio Domain Security
  slug: renasant-bio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: renasant-bio
tags:
- Kidney Disease
- Small Molecule Therapeutics
- Autosomal Dominant Polycystic Kidney Disease
- Therapeutics
website: https://www.renasantbio.com/
---
