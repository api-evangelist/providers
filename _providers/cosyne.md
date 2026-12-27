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
- description: Cosyne provides AI-driven drug discovery services; no public developer API is documented.
  name: Cosyne API
  slug: cosyne-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cosyne/hosts/cosyne-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosyne-hosts.yml
- group: other
  href: https://artifacts.apis.io/cosyne/vendors/cosyne-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosyne-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cosyne-therapeutics
- group: auth
  href: https://artifacts.apis.io/cosyne/security/cosyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosyne-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cosyne.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cosyne.com/news
- group: other
  title: ''
  type: Team
  url: https://www.cosyne.com/team
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cosyne.com/legal
- group: company
  title: ''
  type: Blog
  url: https://www.cosyne.com/news
- group: other
  title: ''
  type: Team
  url: https://www.cosyne.com/team
- group: other
  href: https://artifacts.apis.io/cosyne/privacy/cosyne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cosyne-privacy-policy.yml
created: '2026-10-29'
description: CoSyne Therapeutics is a vertically integrated AI drug discovery company aiming to bring speed to precision medicine through polymathic AI, focusing on under‑served brain diseases. The company leverages advanced machine learning to accelerate target identification, lead optimization, and clinical translation, delivering innovative therapies for patients with brain cancer and related neurological disorders.
image: https://cdn.prod.website-files.com/650969a1ec1722ed74a047a9/66028e2834e7943c6554f59a_Cosyne%20Therapeutics%20Precision%20Medicine%20for%20Brain%20Cancer%20through%20Polymathic%20AI.png
layout: provider
modified: '2026-10-29'
name: Cosyne
nav: Providers
network: true
overview: 'Cosyne is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug Discovery, Precision Medicine, and Brain Cancer.


  Cosyne''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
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
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cosyne/cosyne-2026-11-03T125430.png
security:
- kind: domain-security
  name: Cosyne Domain Security
  slug: cosyne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cosyne
tags:
- Company
- Artificial Intelligence
- Drug Discovery
- Precision Medicine
- Brain Cancer
website: https://www.cosyne.com/
---
