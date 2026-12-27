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
- group: auth
  href: https://artifacts.apis.io/confiant/well-known/confiant-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/confiant-status-security.txt
- group: agent
  href: https://artifacts.apis.io/confiant/well-known/confiant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/confiant-well-known.yml
- group: other
  href: https://artifacts.apis.io/confiant/hosts/confiant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/confiant-hosts.yml
- group: other
  href: https://artifacts.apis.io/confiant/vendors/confiant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/confiant-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.confiant.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.confiant.com/
- group: auth
  title: ''
  type: Security
  url: https://www.confiant.com/solutions/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.confiant.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.confiant.com/news
- group: company
  title: ''
  type: Blog
  url: https://blog.confiant.com/
- group: auth
  href: https://artifacts.apis.io/confiant/security/confiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confiant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.confiant.com/
- group: commercial
  href: https://artifacts.apis.io/confiant/terms/confiant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/confiant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/confiant/privacy/confiant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/confiant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/confiant/eligibility/confiant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/confiant-eligibility.yml
coverage:
  checked: '2026-10-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.confiant.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Confiant provides a leading ad security and quality platform that protects brands, publishers, and platforms from malicious advertising, fraud, and brand safety risks. Their solution offers real‑time detection, comprehensive analytics, and customizable policies to ensure safe ad experiences across the digital ecosystem. Founded to combat the growing threat of malvertising, Confiant serves thousands of customers worldwide, delivering visibility into ad supply chains and mitigating revenue loss caused by unsafe ads.
image: https://www.confiant.com/hubfs/website_assets/images/Logo_Image.jpg
layout: provider
modified: '2026-10-10'
name: Confiant
nav: Providers
network: true
overview: 'Confiant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ad Security, Ad Quality, Privacy, Publishers, and Platform.


  Confiant''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/confiant/confiant-2026-11-03T125051.png
security:
- kind: domain-security
  name: Confiant Domain Security
  slug: confiant-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: confiant
tags:
- Ad Security
- Ad Quality
- Privacy
- Publishers
- Platform
- Digital Advertising
- Malvertising
website: https://www.confiant.com/
---
