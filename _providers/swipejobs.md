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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.swipejobs.com/privacy
- group: agent
  href: https://artifacts.apis.io/swipejobs/llms/swipejobs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swipejobs-llms.txt
- group: other
  href: https://artifacts.apis.io/swipejobs/hosts/swipejobs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swipejobs-hosts.yml
- group: other
  href: https://artifacts.apis.io/swipejobs/vendors/swipejobs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swipejobs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swipejobs.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swipejobs.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.swipejobs.com/blog
- group: auth
  href: https://artifacts.apis.io/swipejobs/security/swipejobs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/swipejobs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/swipejobs/security/swipejobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swipejobs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swipejobs.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.swipejobs.com/mcp
  - status: 403
    url: https://www.swipejobs.com/mcp
  - status: 200
    url: https://www.swipejobs.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Swipejobs provides an AI‑driven job matching platform that connects talent with employers through a flexible, real‑time onboarding and job management system. Operating in the US and UK and expanding to Australia, the service offers job seekers a free app and employers a full‑service recruiting solution, including custom onboarding, scheduling, and compliance tools. The company emphasizes transparency with a Trust Center, privacy policy, and security resources, and maintains a blog and case‑studies to inform users about its AI talent platform.
image: https://www.swipejobs.com/images/og/swipejobs-share-open-doors.jpg
layout: provider
modified: '2026-12-22'
name: Swipejobs
nav: Providers
network: true
overview: 'Swipejobs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Job Matching, and Talent Platform.


  Swipejobs'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swipejobs Domain Security
  slug: swipejobs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Swipejobs Trust Center
  slug: swipejobs-trust-center
  summary_line: GDPR
slug: swipejobs
tags:
- Company
- Artificial Intelligence
- Recruiting
- Job Matching
- Talent Platform
website: https://www.swipejobs.com
---
