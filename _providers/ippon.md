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
  href: https://artifacts.apis.io/ippon/well-known/ippon-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ippon-blog-security.txt
- group: auth
  href: https://artifacts.apis.io/ippon/well-known/ippon-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ippon-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ippon/well-known/ippon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ippon-well-known.yml
- group: other
  href: https://artifacts.apis.io/ippon/hosts/ippon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ippon-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ippon/security/ippon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ippon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fr.ippon.tech/
- group: company
  title: ''
  type: Blog
  url: https://blog.ippon.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ippontech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fr.ippon.tech/ippon/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fr.ippon.tech/ippon/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://fr.ippon.tech/contact
coverage:
  checked: '2026-11-24'
  detail: Ippon Technologies is an IT consulting firm whose site (fr.ippon.tech) sells services and offers no API, developer portal or contract; ippon.tech/openapi.json, /api and api.ippon.tech returned nothing.
  evidence:
  - status: 301
    url: https://ippon.tech/
  - status: 503
    url: https://fr.ippon.tech/openapi.json
  - status: 403
    url: https://ippon.tech/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Ippon Technologies is an IT consulting firm (about 700 experts worldwide) delivering data, product development, digital consulting, cloud and DevOps, enterprise architecture, software engineering and custom generative-AI solutions, including a CleanAPI advisory offer. It publishes no public API, developer portal or machine-readable contract of its own; its open-source work lives in the ippontech GitHub organization.
layout: provider
modified: '2026-11-24'
name: Ippon Technologies
nav: Providers
network: true
overview: 'Ippon Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, IT Services, Cloud, and Generative AI.


  Ippon Technologies'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 17.9
      score: 9.7
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ippon Technologies Domain Security
  slug: ippon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ippon
tags:
- Company
- Consulting
- IT Services
- Cloud
- Generative AI
- Software Engineering
website: https://fr.ippon.tech/
---
