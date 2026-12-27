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
  href: https://artifacts.apis.io/ngt-academy/hosts/ngt-academy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ngt-academy-hosts.yml
- group: other
  href: https://artifacts.apis.io/ngt-academy/vendors/ngt-academy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ngt-academy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ngt.academy/press
- group: company
  title: ''
  type: Blog
  url: https://ngt.academy/blog
- group: auth
  href: https://artifacts.apis.io/ngt-academy/security/ngt-academy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngt-academy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ngt.academy
coverage:
  checked: '2026-12-17'
  detail: NGT Academy provides education services and does not expose a software API.
  evidence:
  - status: 200
    url: https://ngt.academy
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: NGT Academy provides IT career training focused on network and cybersecurity. Founded by industry veterans, the academy offers programs for beginners to advanced professionals, including military veterans and AI-focused tracks. Their curriculum combines hands‑on labs, mentorship, and job placement assistance, aiming to help students launch successful IT careers. Backed by Y Combinator and featured on Trustpilot, NGT Academy emphasizes practical skills that employers need in today’s evolving tech landscape.
image: https://cdn.prod.website-files.com/69f3e35f9794b8a3937dedee/6a288f9d4d6485f0744d2b8f_NGT-OG-Image.png
layout: provider
modified: '2026-12-17'
name: NGT Academy
nav: Providers
network: true
overview: 'NGT Academy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, IT Training, Cybersecurity, and Networking.


  NGT Academy''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 18.4
      score: 2.8
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NGT Academy Domain Security
  slug: ngt-academy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ngt-academy
tags:
- Company
- Education
- IT Training
- Cybersecurity
- Networking
- Career Development
website: https://ngt.academy
---
