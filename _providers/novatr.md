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
- group: agent
  href: https://artifacts.apis.io/novatr/llms/novatr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novatr-llms.txt
- group: other
  href: https://artifacts.apis.io/novatr/hosts/novatr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novatr-hosts.yml
- group: other
  href: https://artifacts.apis.io/novatr/vendors/novatr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novatr-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.novatr.com/blog/bim-360
- group: docs
  title: ''
  type: Documentation
  url: https://docs.novatr.com/
- group: auth
  href: https://artifacts.apis.io/novatr/security/novatr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novatr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novatr.com
- group: start
  title: ''
  type: Login
  url: https://www.novatr.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novatr.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novatr.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.novatr.com/contact-us
coverage:
  checked: '2026-12-25'
  detail: Novatr is an online education platform (cohort-based BIM/AEC certifications); it ships no public API, SDK, webhooks or developer portal — api.novatr.com is the internal Next.js/Node application backend (returns JSON 404s for every unauthenticated path) and docs.novatr.com is a parked TinyURL branded-shortener domain, not developer documentation.
  evidence:
  - status: 404
    url: https://api.novatr.com/
  - status: 404
    url: https://api.novatr.com/openapi.json
  - status: 404
    url: https://api.novatr.com/graphql
  - status: 200
    url: https://docs.novatr.com/
  - status: 404
    url: https://www.novatr.com/developers
  - status: 404
    url: https://www.novatr.com/api
  - status: 404
    url: https://www.novatr.com/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Novatr is an online education platform for AEC (Architecture, Engineering and Construction) professionals, offering cohort-based, expert-led certification programs in Building Information Modeling (BIM), computational design, advanced construction management, and digital construction technology. Learners access live-online programs, mentor feedback, hands-on projects, and career services across a global community of architects, engineers, and designers.
image: https://drt8cv58r2b23.cloudfront.net/images/metaImage/default.jpg
layout: provider
modified: '2026-12-25'
name: Novatr
nav: Providers
network: true
overview: 'Novatr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, BIM, Architecture, Engineering, and Construction.


  Novatr''s developer surface includes engineering blog, documentation, support, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novatr Domain Security
  slug: novatr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novatr
tags:
- Education
- BIM
- Architecture
- Engineering
- Construction
- AEC
- E-Learning
- Certification
- Design
website: https://www.novatr.com
---
