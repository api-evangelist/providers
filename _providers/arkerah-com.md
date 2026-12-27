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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/arkerah-com/llms/arkerah-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arkerah-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/arkerah-com/well-known/arkerah-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arkerah-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/arkerah-com/hosts/arkerah-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arkerah-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/arkerah-com/vendors/arkerah-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arkerah-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arkerah-com/security/arkerah-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arkerah-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arkerah.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arkerah.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arkerah.com/terms
- group: commercial
  href: https://artifacts.apis.io/arkerah-com/terms/arkerah-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arkerah-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arkerah-com/privacy/arkerah-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arkerah-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arkerah-com/eligibility/arkerah-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arkerah-com-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: No documentation host or machine‑readable API specification was found on arkerah.com or its subdomains.
  evidence:
  - status: 200
    url: https://arkerah.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: arkerah is a European job‑matching service that ranks open corporate positions in the Netherlands, Belgium, France, Germany and Spain against a candidate’s profile. It hides roles the candidate is unlikely to obtain and automatically generates a tailored CV for each suitable position. The platform is free to use, offers AI‑assisted storytelling, and provides transparent ranking methodology. Founded to simplify job search, arkerah leverages data‑driven algorithms and a user‑friendly web interface to streamline applications across multiple markets, helping job seekers focus on realistic opportunities.
image: https://arkerah.com/brand/arkerah-icon-512.png
layout: provider
modified: '2026-11-01'
name: arkerah
nav: Providers
network: true
overview: arkerah is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Matching, Careers, Europe, and Artificial Intelligence.
random_paper: 18
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arkerah-com/arkerah-com-2026-12-08T192832.png
security:
- kind: domain-security
  name: arkerah Domain Security
  slug: arkerah-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arkerah-com
tags:
- Job Matching
- Careers
- Europe
- Artificial Intelligence
website: https://arkerah.com/
---
