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
  href: https://artifacts.apis.io/lomnido/hosts/lomnido-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lomnido-hosts.yml
- group: other
  href: https://artifacts.apis.io/lomnido/vendors/lomnido-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lomnido-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lomnido/security/lomnido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lomnido-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lomnido.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lomnido.com/resources-overview
- group: operate
  title: ''
  type: Contact
  url: https://lomnido.com/kontakt
- group: commercial
  title: ''
  type: Legal
  url: https://lomnido.com/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lomnido.com/datenschutz
- group: other
  href: https://artifacts.apis.io/lomnido/privacy/lomnido-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lomnido-privacy-policy.yml
coverage:
  checked: '2026-10-21'
  detail: The Lomnido website is a JavaScript‑rendered single‑page app with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://lomnido.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Lomnido – ServiceHub ist eine digitale Plattform, die die Provider‑Steuerung in ITSM‑ und ESM‑Umgebungen automatisiert. Sie digitalisiert Prozesse, verbindet Tools und ermöglicht klare KPIs, reibungslose Abläufe und Top‑Service für Unternehmen. Das System unterstützt Multi‑Provider‑Strukturen, verbessert Zusammenarbeit und reduziert Reibungsverluste, wodurch Kunden schneller starten und ihre Service‑Collaboration optimieren können.
image: https://cdn.prod.website-files.com/68af1108f419a7c7ceedb9b2/6a4f77630ccd41f07f9c0c55_Open%20graph%20Image%20ServiceHub.jpg
layout: provider
modified: '2026-10-21'
name: Lomnido
nav: Providers
network: true
overview: 'Lomnido is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Service Hub, ITSM, Provider Management, and Collaboration.


  Lomnido''s developer surface includes documentation, legal docs, and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lomnido/lomnido-2026-11-03T135037.png
security:
- kind: domain-security
  name: Lomnido Domain Security
  slug: lomnido-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lomnido
tags:
- Company
- Service Hub
- ITSM
- Provider Management
- Collaboration
website: https://lomnido.com/
---
