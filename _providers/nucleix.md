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
api_count: 1
apis:
- description: Public API documentation not found; website provides product information but no machine‑readable contract.
  name: Nucleix API
  slug: nucleix-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nucleix/hosts/nucleix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nucleix-hosts.yml
- group: other
  href: https://artifacts.apis.io/nucleix/vendors/nucleix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nucleix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nucleix.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nucleix.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://nucleix.com/blog/customer_area_files/bladder-epicheck-software-v1-9-52/
- group: auth
  href: https://artifacts.apis.io/nucleix/security/nucleix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nucleix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nucleix.com
coverage:
  checked: '2026-12-17'
  detail: Website provides product information but no public machine‑readable API specification was found despite probing common spec URLs and docs hosts.
  evidence:
  - status: 404
    url: https://nucleix.com/openapi.json
  - status: 404
    url: https://api.nucleix.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Nucleix develops, manufactures, and markets non‑invasive molecular cancer diagnostic tests. Its flagship products include Bladder EpiCheck, a urine test for bladder cancer monitoring, and Lung Epicheck, a blood test for early detection of lung cancer. Founded in 2008 and headquartered in Rehovot, Israel, Nucleix partners with leading clinical centers worldwide to provide early cancer detection solutions.
layout: provider
modified: '2026-12-17'
name: Nucleix
nav: Providers
network: true
overview: 'Nucleix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Cancer, Molecular Testing, and Healthcare.


  Nucleix''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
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
  name: Nucleix Domain Security
  slug: nucleix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nucleix
tags:
- Company
- Diagnostics
- Cancer
- Molecular Testing
- Healthcare
website: https://nucleix.com
---
