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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/iterative-scopes/hosts/iterative-scopes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iterative-scopes-hosts.yml
- group: other
  href: https://artifacts.apis.io/iterative-scopes/vendors/iterative-scopes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iterative-scopes-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iterative.health/terms-and-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iterative.health/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://iterative.health/news/
- group: company
  title: ''
  type: Blog
  url: https://iterative.health/latest-news/blog/category/news/
- group: auth
  href: https://artifacts.apis.io/iterative-scopes/security/iterative-scopes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iterative-scopes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iterative-scopes/security/iterative-scopes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iterative-scopes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iterative.health
coverage:
  checked: '2026-12-04'
  detail: No public API documentation or machine-readable contract was found for iterative.health.
  evidence:
  - status: error
    url: https://api.iterative.health/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: Iterative Health operates a global network of community‑based research sites that conduct clinical trials in gastroenterology, hepatology, obesity, and cardiology. It connects pharmaceutical sponsors and contract research organizations with providers to accelerate enrollment, reduce operational burden, and bring therapies to market faster.
image: https://iterative.health/wp-content/uploads/2025/09/Social-share-1-copy.jpg
layout: provider
modified: '2026-12-04'
name: Iterative Scopes
nav: Providers
network: true
overview: 'Iterative Scopes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Trials, Research Sites, Gastroenterology, Hepatology, and Obesity.


  Iterative Scopes'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.79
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iterative-scopes/iterative-scopes-2026-12-08T221422.png
security:
- kind: domain-security
  name: Iterative Scopes Domain Security
  slug: iterative-scopes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Iterative Scopes Vulnerability Disclosure
  slug: iterative-scopes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iterative-scopes
tags:
- Clinical Trials
- Research Sites
- Gastroenterology
- Hepatology
- Obesity
- Cardiology
- Sponsors
- Providers
website: https://iterative.health
---
