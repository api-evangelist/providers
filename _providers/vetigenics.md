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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vetigenics/hosts/vetigenics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vetigenics-hosts.yml
- group: other
  href: https://artifacts.apis.io/vetigenics/vendors/vetigenics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vetigenics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vetigenics.com/news/
- group: auth
  href: https://artifacts.apis.io/vetigenics/security/vetigenics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetigenics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetigenics.com/
- group: company
  title: ''
  type: Blog
  url: https://vetigenics.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://vetigenics.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetigenics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetigenics.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://vetigenics.com/careers/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vetigenics
created: '2026-12-24'
description: 'Vetigenics is a pet biotech company pioneering precision medicine for pets with cancer and other chronic diseases through targeted antibody-based therapies, including monoclonal antibodies for dogs and cats. Founded in 2017 through a National Cancer Institute SBIR award, it runs a proprietary fully canine phage display library (the CANIBODY Platform) for discovering canine antibodies, and advances veterinary immunotherapy, comparative oncology and clinical trials for dogs. Surfaced via the API Evangelist harvest backlog (source: secondary-market, Nasdaq Private Market); no public developer API is published on its site.'
image: https://vetigenics.com/wp-content/uploads/2023/07/vetigenics-banner-company.jpg
layout: provider
modified: '2026-12-24'
name: Vetigenics
nav: Providers
network: true
overview: 'Vetigenics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Animal Health, Veterinary Medicine, and Monoclonal Antibodies.


  Vetigenics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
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
  name: Vetigenics Domain Security
  slug: vetigenics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vetigenics
tags:
- Company
- Biotechnology
- Animal Health
- Veterinary Medicine
- Monoclonal Antibodies
- Oncology
- Clinical Trials
website: https://vetigenics.com/
---
