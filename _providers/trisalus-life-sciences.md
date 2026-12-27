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
  href: https://artifacts.apis.io/trisalus-life-sciences/well-known/trisalus-life-sciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trisalus-life-sciences-well-known.yml
- group: other
  href: https://artifacts.apis.io/trisalus-life-sciences/hosts/trisalus-life-sciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trisalus-life-sciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/trisalus-life-sciences/vendors/trisalus-life-sciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trisalus-life-sciences-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trisaluslifesci.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trisaluslifesci.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/trisalus-life-sciences/security/trisalus-life-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trisalus-life-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trisaluslifesci.com
coverage:
  checked: '2026-12-23'
  detail: TriSalus Life Sciences provides biotech services and does not expose a public API.
  evidence:
  - status: 200
    url: https://trisaluslifesci.com
  reason: tenant-only
  state: none
created: '2026-12-23'
description: TriSalus Life Sciences is a private biotechnology company focused on developing innovative therapies and diagnostic tools. The company leverages advanced genomics and data-driven research to address unmet medical needs, aiming to improve patient outcomes across a range of diseases. While the firm is no longer publicly traded, its scientific initiatives continue to influence the biotech sector.
image: https://trisaluslifesci.com/wp-content/uploads/2022/07/OGG-home-social-media.jpg
layout: provider
modified: '2026-12-23'
name: TriSalus Life Sciences
nav: Providers
network: true
overview: TriSalus Life Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Healthcare, Private Company, Life Sciences, and Company.
random_paper: 38
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TriSalus Life Sciences Domain Security
  slug: trisalus-life-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trisalus-life-sciences
tags:
- Biotechnology
- Healthcare
- Private Company
- Life Sciences
- Company
website: https://trisaluslifesci.com
---
