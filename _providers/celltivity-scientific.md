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
  href: https://artifacts.apis.io/celltivity-scientific/hosts/celltivity-scientific-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celltivity-scientific-hosts.yml
- group: other
  href: https://artifacts.apis.io/celltivity-scientific/vendors/celltivity-scientific-vendors.yml
  title: ''
  type: Vendors
  url: vendors/celltivity-scientific-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.celltivity.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celltivity.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.celltivity.com/news
- group: start
  title: ''
  type: Login
  url: https://www.celltivity.com/login
- group: auth
  href: https://artifacts.apis.io/celltivity-scientific/security/celltivity-scientific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celltivity-scientific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.celltivity.com
- group: commercial
  href: https://artifacts.apis.io/celltivity-scientific/terms/celltivity-scientific-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/celltivity-scientific-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/celltivity-scientific/privacy/celltivity-scientific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celltivity-scientific-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/celltivity-scientific/eligibility/celltivity-scientific-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/celltivity-scientific-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/celltivity-scientific/data-license/celltivity-scientific-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/celltivity-scientific-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: The company provides only a marketing website with no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.celltivity.com
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: CellTivity Scientific is a medical technology company developing point‑of‑care biopsy imaging tools for cancer diagnostics. Their Van Gogh™ system provides real‑time metabolic imaging of fresh biopsy tissue, enabling clinicians to assess sample adequacy instantly and improve diagnostic yield. Founded in 2025 and rebranded from Aquyre Biosciences, the firm aims to accelerate cancer detection and streamline pathology workflows.
image: https://cdn.prod.website-files.com/6758866482544aeba0adc14d/68c0c425a2ca1619cbc60376_7f8ca94918848b6a288fc41d10b726f2_CellTivity%20Scientific%20Open%20Graph.jpg
layout: provider
modified: '2026-10-07'
name: CellTivity Scientific
nav: Providers
network: true
overview: CellTivity Scientific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Technology, Cancer Diagnostics, Biopsy Imaging, Real Time Imaging, and Metabolism.
random_paper: 39
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celltivity-scientific/celltivity-scientific-2026-11-03T123625.png
security:
- kind: domain-security
  name: CellTivity Scientific Domain Security
  slug: celltivity-scientific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: celltivity-scientific
tags:
- Medical Technology
- Cancer Diagnostics
- Biopsy Imaging
- Real Time Imaging
- Metabolism
website: https://www.celltivity.com
---
