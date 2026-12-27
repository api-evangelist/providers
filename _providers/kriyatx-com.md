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
  href: https://artifacts.apis.io/kriyatx-com/vendors/kriyatx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kriyatx-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/kriyatx-com/hosts/kriyatx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kriyatx-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kriyatx.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.kriyatx.com/support/home?logged_out=true
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kriyatx.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.kriyatx.com/news
- group: company
  title: ''
  type: Website
  url: https://kriyatx.com
- group: auth
  href: https://artifacts.apis.io/kriyatx-com/security/kriyatx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kriyatx-com-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.kriyatx.com/mcp
  - status: 200
    url: https://kriyatx.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Kriya Therapeutics is a biopharmaceutical company focused on developing durable medicines that replace chronic re‑treatment with a single administration. Their platform aims to create therapeutic solutions that can scale to millions of patients, addressing long‑term disease management with innovative, long‑acting drug candidates. The company emphasizes scientific rigor, patient outcomes, and scalable manufacturing to bring transformative treatments to market.
image: https://kriya-tx.transforms.svdcdn.com/production/images/kriya-share-image.jpg?w=1200&h=630&q=82&auto=format&fit=crop&dm=1787163713&s=6173efcf971b5c88f914a29b8be1ef5f
layout: provider
modified: '2026-12-14'
name: Kriya Therapeutics
nav: Providers
network: true
overview: 'Kriya Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Therapeutics, Durable Medicines, Clinical Innovation, and Healthcare.


  Kriya Therapeutics'' developer surface includes support and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 50.0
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
  name: Kriya Therapeutics Domain Security
  slug: kriyatx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kriyatx-com
tags:
- Biopharma
- Therapeutics
- Durable Medicines
- Clinical Innovation
- Healthcare
website: https://kriyatx.com
---
