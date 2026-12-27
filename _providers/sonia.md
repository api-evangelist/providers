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
  href: https://artifacts.apis.io/sonia/hosts/sonia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sonia-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonia/vendors/sonia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sonia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sonia/security/sonia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soniahealth.com
- group: company
  title: ''
  type: Blog
  url: https://soniahealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soniahealth.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soniahealth.com/terms.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://soniahealth.com/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonia-health/
- group: other
  title: ''
  type: X
  url: https://x.com/Sonia_Health
coverage:
  checked: '2026-12-23'
  detail: Sonia ships only a consumer mobile app (download links go to sonia.onelink.me) plus an enterprise partnership form; soniahealth.com has no docs, developer, API or llms.txt page and api./docs. subdomains do not resolve.
  evidence:
  - status: 200
    url: https://soniahealth.com
  - status: 404
    url: https://soniahealth.com/docs
  - status: 404
    url: https://soniahealth.com/developers
  - status: 404
    url: https://soniahealth.com/api
  - status: 404
    url: https://soniahealth.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sonia (Sonia Health) is a Y Combinator-backed, San Francisco-based mental wellness company whose consumer app offers AI coaching for emotional support by voice or text (Sonia AI), an AI couples coach (Sonia Couples), and licensed-therapist video care with AI support in between (Sonia Care, California). It also sells to employers, providers and payers through a partnership form. Sonia publishes no public API, SDK or developer program.
image: https://soniahealth.com/sonia-social-card-v4.png
layout: provider
modified: '2026-12-23'
name: Sonia
nav: Providers
network: true
overview: 'Sonia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Artificial Intelligence, Digital Health, and Wellness.


  Sonia''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 12.1
      score: 11.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sonia Domain Security
  slug: sonia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sonia
tags:
- Company
- Mental Health
- Artificial Intelligence
- Digital Health
- Wellness
- Consumer App
- Therapy
website: https://soniahealth.com
---
