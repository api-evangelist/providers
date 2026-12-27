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
- description: API documentation for Newomics
  name: Newomics API
  slug: newomics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/newomics/hosts/newomics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/newomics/vendors/newomics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newomics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newomics.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.newomics.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.newomics.com/register-for-newomics-asms-2022-breakfast-talk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newomics.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.newomics.com/news/725/
- group: docs
  title: ''
  type: Documentation
  url: https://www.newomics.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.newomics.com/blog/
- group: auth
  href: https://artifacts.apis.io/newomics/security/newomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.newomics.com/
coverage:
  detail: Guides page renders HTML with JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.newomics.com/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Newomics provides the UniESI unified multiomics platform, an ion source with swappable nanoflow and microflow modules for low‑flow electrospray mass spectrometry. The system is compatible with Thermo, Bruker, Agilent, Shimadzu and Waters instruments and is used in clinical diagnostics, biomarker discovery, drug development, food and environmental monitoring, and forensic analysis.
layout: provider
modified: '2026-12-16'
name: Newomics
nav: Providers
network: true
overview: 'Newomics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mass Spectrometry, Multiomics, Clinical Diagnostics, Biomarker Discovery, and Drug Development.


  Newomics'' developer surface includes support, signup flow, documentation, engineering blog, and 7 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 5
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Newomics Domain Security
  slug: newomics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: newomics
tags:
- Mass Spectrometry
- Multiomics
- Clinical Diagnostics
- Biomarker Discovery
- Drug Development
- Food Monitoring
- Environmental Monitoring
- Forensic Analysis
website: https://www.newomics.com/
---
