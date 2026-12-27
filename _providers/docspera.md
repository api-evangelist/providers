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
- group: auth
  href: https://artifacts.apis.io/docspera/well-known/docspera-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docspera-status-security.txt
- group: agent
  href: https://artifacts.apis.io/docspera/well-known/docspera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docspera-well-known.yml
- group: other
  href: https://artifacts.apis.io/docspera/hosts/docspera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docspera-hosts.yml
- group: other
  href: https://artifacts.apis.io/docspera/vendors/docspera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docspera-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docspera.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://docspera.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.docspera.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docspera.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.docspera.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.docspera.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.docspera.com/blog/
- group: auth
  href: https://artifacts.apis.io/docspera/security/docspera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docspera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.docspera.com
- group: commercial
  href: https://artifacts.apis.io/docspera/terms/docspera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docspera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docspera/privacy/docspera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docspera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docspera/eligibility/docspera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docspera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/docspera/data-license/docspera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docspera-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: Docs are served as HTML pages with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 0
    url: https://api.docspera.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: DocSpera provides a Surgery Care Operating System, a digital backbone for procedural care that connects the entire procedure-driven care lifecycle—from pre‑op coordination to real‑world evidence. It serves MedTech OEMs, health systems, and payors, offering smart scheduling, patient readiness, analytics, AI engagement, and outcome reporting, with compliance certifications such as GDPR, ISO 27001, and SOC 2 Type II.
layout: provider
modified: '2026-10-23'
name: Docspera
nav: Providers
network: true
overview: 'Docspera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Software-as-a-Service, Surgery, Medical Technology, and Platform.


  Docspera''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 18.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docspera/docspera-2026-11-03T130851.png
security:
- kind: domain-security
  name: Docspera Domain Security
  slug: docspera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: docspera
tags:
- Healthcare
- Software-as-a-Service
- Surgery
- Medical Technology
- Platform
- Compliance
website: https://www.docspera.com
---
