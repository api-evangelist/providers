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
  href: https://artifacts.apis.io/vedabio/hosts/vedabio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vedabio-hosts.yml
- group: other
  href: https://artifacts.apis.io/vedabio/vendors/vedabio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vedabio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vedabio/security/vedabio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vedabio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vedabio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vedabio.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vedabio.com/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://www.vedabio.com/news-press
- group: operate
  title: ''
  type: Contact
  url: https://www.vedabio.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vedabioinc/
coverage:
  checked: '2026-12-24'
  detail: VedaBio builds a CRISPR-based point-of-care diagnostic instrument and cartridge (not yet FDA cleared); its site at www.vedabio.com has no developer, docs, API or integrations pages, no llms.txt (404), and no GitHub org (404).
  evidence:
  - status: 200
    url: https://www.vedabio.com
  - status: 200
    url: https://www.vedabio.com/technology
  - status: 404
    url: https://www.vedabio.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: VedaBio, Inc. is a San Diego molecular diagnostics company developing a CRISPR-based detection platform that works without target amplification. Its product, a benchtop instrument paired with a single-use cartridge, is designed to run a syndromic respiratory panel at the point of care in urgent-care settings in under ten minutes, with no lab or trained operator. The system is in development and not yet FDA cleared. VedaBio publishes no public API, SDK or developer program.
image: https://cdn.prod.website-files.com/6a29f77b48c9aefc1d9f899a/6a88dccd560e71feea7d1a11_vedabio-urgent-care-card-2400x1350.jpg
layout: provider
modified: '2026-12-24'
name: VedaBio
nav: Providers
network: true
overview: VedaBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Molecular Diagnostics, CRISPR, and Healthcare.
random_paper: 10
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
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
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VedaBio Domain Security
  slug: vedabio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vedabio
tags:
- Company
- Diagnostics
- Molecular Diagnostics
- CRISPR
- Healthcare
- Biotechnology
- Point of Care
website: https://www.vedabio.com
---
