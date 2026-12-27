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
  href: https://artifacts.apis.io/kidoodle-tv/hosts/kidoodle-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kidoodle-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/kidoodle-tv/vendors/kidoodle-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kidoodle-tv-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kidoodle.tv/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kidoodle.tv/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://kidoodle.tv/login
- group: auth
  href: https://artifacts.apis.io/kidoodle-tv/security/kidoodle-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kidoodle-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kidoodle.tv
coverage:
  checked: '2026-12-05'
  detail: No public API documentation or machine-readable contract discovered on kidoodle.tv.
  evidence:
  - status: 200
    url: https://kidoodle.tv
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Kidoodle.TV provides a safe streaming platform for children, offering a curated library of over 50,000 episodes across early learning, entertainment, and educational categories. All content is screened by human reviewers to ensure age‑appropriate material, and the service includes parental controls, viewing analytics, and multi‑device support. The company emphasizes privacy, with no intrusive algorithms, and offers resources for parents and educators through its website and support channels.
image: https://kidoodle.tv/images/meta-poster.jpg
layout: provider
modified: '2026-12-05'
name: Kidoodle.TV
nav: Providers
network: true
overview: Kidoodle.TV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Kids, Education, and Parental Control.
random_paper: 2
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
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
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kidoodle-tv/kidoodle-tv-2026-12-08T222741.png
security:
- kind: domain-security
  name: Kidoodle.TV Domain Security
  slug: kidoodle-tv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kidoodle-tv
tags:
- Company
- Streaming
- Kids
- Education
- Parental Control
website: https://kidoodle.tv
---
