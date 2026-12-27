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
- description: Coforge does not publish a public API; the company offers AI engineering services.
  name: Coforge API
  slug: coforge-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/coforge/llms/coforge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coforge-llms.txt
- group: other
  href: https://artifacts.apis.io/coforge/hosts/coforge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coforge-hosts.yml
- group: other
  href: https://artifacts.apis.io/coforge/vendors/coforge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coforge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coforge.com/terms-use?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coforge.com/privacy-statement?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://blog.coforge.com/blog
- group: auth
  href: https://artifacts.apis.io/coforge/security/coforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coforge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coforge.com
coverage:
  checked: '2026-12-13'
  detail: Coforge provides AI engineering services but does not offer a public developer program or API.
  evidence:
  - status: 200
    url: https://www.coforge.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Coforge is a global AI engineering company that partners with enterprises to deliver AI‑native solutions, combining deep industry expertise with advanced technology. It offers services across digital transformation, cloud, automation, and data analytics, helping clients achieve measurable business outcomes. Coforge’s portfolio includes consulting, implementation, and managed services, emphasizing innovation and quality to drive growth for organizations worldwide.
image: https://www.coforge.com/hubfs/Imported_Blog_Media/coforge-share-logo-1-1.png
layout: provider
modified: '2026-12-13'
name: Coforge
nav: Providers
network: true
overview: 'Coforge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Consulting, and Digital Transformation.


  Coforge''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Coforge Domain Security
  slug: coforge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coforge
tags:
- Company
- Artificial Intelligence
- Engineering
- Consulting
- Digital Transformation
website: https://coforge.com
---
