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
  type: TermsOfService
  url: https://www.journaltech.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.journaltech.com/privacy-center?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://www.journaltech.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.journaltech.com/
- group: other
  href: https://artifacts.apis.io/journaltechnologiesinc/hosts/journaltechnologiesinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/journaltechnologiesinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/journaltechnologiesinc/vendors/journaltechnologiesinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/journaltechnologiesinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/journaltechnologiesinc/security/journaltechnologiesinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/journaltechnologiesinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://journaltech.com
coverage:
  checked: '2026-12-19'
  detail: No API documentation or machine-readable contract was found on the company's website or discovered hosts.
  evidence:
  - status: 200
    url: https://journaltech.com
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Journal Technologies provides legal technology solutions, including the eCourt case management system for appellate, superior, municipal, traffic, probate, and drug courts, and specialized case management platforms such as eDefender for public defenders, eProsecutor for state, county, and city prosecutors, and eSupervision for probation, parole, and court services. The company also offers ancillary products eFile-it for electronic filing and ePay-it for online court‑associated fee payments, targeting courts, prosecutors, public defenders, and related justice agencies.
image: https://www.journaltech.com/hubfs/home%20link.png
layout: provider
modified: '2026-12-04'
name: Journaltechnologiesinc
nav: Providers
network: true
overview: 'Journaltechnologiesinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Case Management, Courts, Prosecutors, Public Defenders, and Probation.


  Journaltechnologiesinc''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.09
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/journaltechnologiesinc/journaltechnologiesinc-2026-12-08T222016.png
security:
- kind: domain-security
  name: Journaltechnologiesinc Domain Security
  slug: journaltechnologiesinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: journaltechnologiesinc
tags:
- Case Management
- Courts
- Prosecutors
- Public Defenders
- Probation
- E-File
- Payments
website: https://journaltech.com
---
