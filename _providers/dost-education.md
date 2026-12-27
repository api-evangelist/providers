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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/dost-education/hosts/dost-education-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dost-education-hosts.yml
- group: other
  href: https://artifacts.apis.io/dost-education/vendors/dost-education-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dost-education-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dost-education/security/dost-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dost-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dosteducation.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dosteducation.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dosteducation.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DostEducation
coverage:
  checked: '2026-12-15'
  detail: www.dosteducation.com links no API, docs or developer portal, api.dosteducation.com does not resolve, and the 11 DostEducation GitHub repos are internal RapidPro/Glific webhook handlers and analytics pipelines with no OpenAPI, AsyncAPI, GraphQL, .proto or WSDL file in any tree.
  evidence:
  - status: 404
    url: https://www.dosteducation.com/openapi.json
  - status: 200
    url: https://www.dosteducation.com/
  - status: 200
    url: https://www.dosteducation.com/blog
  - status: 200
    url: https://www.dosteducation.com/privacy-policy
  - status: 200
    url: https://github.com/DostEducation
  - status: 200
    url: https://api.github.com/orgs/DostEducation
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Dost Education (registered in India as Dost Learning Foundation) is a New Delhi-based nonprofit, backed by Y Combinator, that has helped families across low-income and rural India since 2016 turn everyday talk, care and play into early learning for children aged 0-6. Families receive short audio phonecasts in their own language on any phone, with no smartphone, internet or reading required, plus WhatsApp story-videos through Bol Saathi, reinforced by Anganwadi workers inside the public system. Dost does not publish a public API or developer portal; its GitHub organization hosts the code behind its programmes.
image: https://cdn.prod.website-files.com/64e8762409760d7f6308c162/6512e09e2507334115637a2a_Dost%20256.png
layout: provider
modified: '2026-12-15'
name: Dost Education
nav: Providers
network: true
overview: 'Dost Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Early Childhood Education, Non-Profit, and EdTech.


  Dost Education''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Dost Education Plans Pricing
  plan_count: 0
  slug: dost-education-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Dost Education Rate Limits
  slug: dost-education-rate-limits
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 18.4
      score: 5.1
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dost Education Domain Security
  slug: dost-education-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dost-education
tags:
- Company
- Education
- Early Childhood Education
- Non-Profit
- EdTech
- India
- Parenting
- Y Combinator
website: https://www.dosteducation.com/
---
