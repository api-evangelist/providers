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
  href: https://artifacts.apis.io/mrbeastjobs/hosts/mrbeastjobs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mrbeastjobs-hosts.yml
- group: other
  href: https://artifacts.apis.io/mrbeastjobs/vendors/mrbeastjobs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mrbeastjobs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mrbeastjobs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mrbeastjobs.com/privacy
- group: auth
  href: https://artifacts.apis.io/mrbeastjobs/security/mrbeastjobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrbeastjobs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mrbeastjobs.com
coverage:
  checked: '2026-12-14'
  detail: No public API contract discovered; site provides job listings without an API.
  evidence:
  - status: 404
    url: https://www.mrbeastjobs.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-14'
description: MrBeastJobs is the career portal for MrBeast’s growing enterprises, offering job opportunities across content creation, corporate functions, the Feastables snack brand, philanthropic initiatives, and product development. The site aggregates listings from public Greenhouse boards, providing candidates with a centralized place to apply for roles that support the expanding entertainment and consumer‑goods empire built by YouTube creator Jimmy Donaldson (MrBeast). It emphasizes a mission to build the most impactful entertainment brand on the planet while fostering a dynamic, purpose‑driven workplace culture.
image: https://www.mrbeastjobs.com/images/og-image.png
layout: provider
modified: '2026-12-14'
name: MrBeast Jobs
nav: Providers
network: true
overview: MrBeast Jobs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Careers, Entertainment, Job, and Greenhouse.
random_paper: 20
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 6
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
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MrBeast Jobs Domain Security
  slug: mrbeastjobs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mrbeastjobs
tags:
- Company
- Careers
- Entertainment
- Job
- Greenhouse
website: https://mrbeastjobs.com
---
