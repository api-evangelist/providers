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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Edurino provides a learning app for children with a developer portal at b2b.edurino.com. The portal describes the API but no machine-readable contract could be retrieved.
  name: Edurino API
  slug: edurino-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/edurino/llms/edurino-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edurino-llms.txt
- group: agent
  href: https://artifacts.apis.io/edurino/well-known/edurino-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edurino-well-known.yml
- group: other
  href: https://artifacts.apis.io/edurino/hosts/edurino-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edurino-hosts.yml
- group: other
  href: https://artifacts.apis.io/edurino/vendors/edurino-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edurino-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.edurino.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.edurino.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://artifacts.edurino.com/home/login
- group: auth
  href: https://artifacts.apis.io/edurino/security/edurino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edurino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edurino.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://b2b.edurino.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.edurino.com/pages/so-funktionierts
- group: company
  title: ''
  type: Blog
  url: https://www.edurino.com/blogs/edurino
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edurino.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edurino.com/policies/terms-of-service
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://b2b.edurino.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Edurino provides a learning app for children, offering educational toys and digital content that combine play with early literacy, numeracy, and cognitive development. The platform includes physical figurines, interactive bundles, and a mobile app that guides kids through learning activities, fostering curiosity and foundational skills in a fun, engaging environment.
image: https://www.edurino.com/cdn/shop/files/210817_Edurino_Logos_RGB_Main_Logo_2B_Rino.png?v=1663754030
layout: provider
modified: '2026-11-30'
name: Edurino
nav: Providers
network: true
overview: 'Edurino is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Children, Learning App, Toys, and EdTech.


  Edurino''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 18.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edurino Domain Security
  slug: edurino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edurino
tags:
- Education
- Children
- Learning App
- Toys
- EdTech
website: https://www.edurino.com/
---
