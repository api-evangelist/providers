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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Locusview provides an enterprise‑scale Digital Construction Management platform for utility infrastructure operators.
  name: Locusview API
  slug: locusview-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/locusview/hosts/locusview-hosts.yml
  title: ''
  type: Hosts
  url: hosts/locusview-hosts.yml
- group: other
  href: https://artifacts.apis.io/locusview/vendors/locusview-vendors.yml
  title: ''
  type: Vendors
  url: vendors/locusview-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.locusview.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.locusview.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/locusview/security/locusview-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/locusview-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/locusview/security/locusview-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locusview-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.locusview.com/
coverage:
  checked: '2026-12-06'
  detail: Attempted to fetch OpenAPI spec at https://api.locusview.com/openapi.json but network error prevented retrieval.
  evidence:
  - status: error
    url: https://api.locusview.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Locusview provides an enterprise‑scale Digital Construction Management platform for utility infrastructure operators. Founded in 2014, it helps gas and electric utilities automate high‑precision data capture in the field, enabling real‑time visibility, streamlined project close‑out, and reduced risk. Over 30 major investor‑owned utilities and 180 contractors use Locusview to manage hundreds of thousands of construction projects worth billions in capital.
image: https://cdn.prod.website-files.com/6440a75a307ba37488eede36/644191a6644ee2b40f02a98d_641497e1f5b604b3c51cc91a_Social%20Share%20Link.jpg
layout: provider
modified: '2026-12-06'
name: Locusview
nav: Providers
network: true
overview: Locusview is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Digital, Platform, GIS, and Energy.
random_paper: 33
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 10.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locusview/locusview-2026-12-08T225146.png
security:
- kind: domain-security
  name: Locusview Domain Security
  slug: locusview-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Locusview Vulnerability Disclosure
  slug: locusview-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: locusview
tags:
- Construction
- Digital
- Platform
- GIS
- Energy
website: https://www.locusview.com/
---
