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
  href: https://artifacts.apis.io/upwardhealth/hosts/upwardhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upwardhealth-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://upwardhealth.com/leadership/
- group: auth
  href: https://artifacts.apis.io/upwardhealth/security/upwardhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upwardhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upwardhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://upwardhealth.com/news-updates/
- group: operate
  title: ''
  type: Support
  url: https://upwardhealth.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upwardhealth.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://upwardhealth.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upward-health/
- group: other
  title: ''
  type: X
  url: https://x.com/UH_Cares
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@upwardhealth
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/upwardhealth
coverage:
  checked: '2026-12-24'
  detail: Upward Health is a home-based medical group whose site upwardhealth.com links no developer portal, API docs or spec, and pre-flight contract discovery on upwardhealth.com and api.upwardhealth.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface (the /mcp path returned the same 403 as its control path).
  evidence:
  - status: 200
    url: https://upwardhealth.com/
  - status: 200
    url: https://upwardhealth.com/news-updates/
  - status: 403
    url: https://upwardhealth.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Upward Health is a home-based, multidisciplinary medical group headquartered in Hauppauge, New York, specializing in primary medical and behavioral care for individuals with complex needs. Its clinical teams of doctors, nurses and community health workers deliver 24/7 whole-person care in the home, treating physical, behavioral and social health needs, and it works with health plans and providers ("Healthcare Comes Home"). The company publishes no public API, developer portal or API documentation on its website. Originally surfaced via the API Evangelist harvest backlog (secondary-market listing).
image: https://upwardhealth.com/wp-content/uploads/2019/06/homepage-temp.jpg
layout: provider
modified: '2026-12-24'
name: Upward Health
nav: Providers
network: true
overview: 'Upward Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Primary Care, and Behavioral Health.


  Upward Health''s developer surface includes engineering blog, support, YouTube channel, and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upward Health Domain Security
  slug: upwardhealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: upwardhealth
tags:
- Company
- Healthcare
- Home Care
- Primary Care
- Behavioral Health
- Medical Group
- Value-Based Care
website: https://upwardhealth.com/
---
