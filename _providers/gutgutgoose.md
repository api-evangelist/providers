---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gutgutgoose/plans/gutgutgoose-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gutgutgoose-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gutgutgoose/llms/gutgutgoose-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gutgutgoose-llms.txt
- group: other
  href: https://artifacts.apis.io/gutgutgoose/hosts/gutgutgoose-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gutgutgoose-hosts.yml
- group: other
  href: https://artifacts.apis.io/gutgutgoose/vendors/gutgutgoose-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gutgutgoose-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gutgutgoose/security/gutgutgoose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gutgutgoose-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gutgutgoose.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://gutgutgoose.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://gutgutgoose.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gutgutgoose.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gutgutgoose.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://gutgutgoose.com/contact
- group: other
  title: ''
  type: X
  url: https://x.com/Gutgutgoose
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gutgutgoose/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/gutgutgoose/
coverage:
  checked: '2026-12-16'
  detail: GutGutGoose sells personalized probiotics direct to consumers; neither its rendered storefront gutgutgoose.com nor its research site labs.gutgutgoose.com links any API, docs or developer page, /docs and /developers return 404, api.gutgutgoose.com does not resolve, and no GitHub org exists.
  evidence:
  - status: 200
    url: https://gutgutgoose.com/
  - status: 200
    url: https://labs.gutgutgoose.com/
  - status: 200
    url: https://labs.gutgutgoose.com/our-tech.html
  - status: 404
    url: https://gutgutgoose.com/docs
  - status: 404
    url: https://gutgutgoose.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: GutGutGoose is a Y Combinator-backed consumer health company that sells personalized probiotics. Customers take an at-home gut microbiome test. The lab sequences the DNA in the sample, models candidate probiotic strains against that gut, and compounds a custom multi-strain formula, with a retest to check which strains colonized. It also runs GutGutGoose Labs (labs.gutgutgoose.com). No public developer API, documentation or developer portal was found on its site.
image: https://gutgutgoose.com/assets/images/msyllefayst0nskxcga32eliocs-f9dc0f992d.png
layout: provider
modified: '2026-12-16'
name: GutGutGoose
nav: Providers
network: true
overview: 'GutGutGoose is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Probiotics, Gut Microbiome, and Personalized Nutrition.


  GutGutGoose''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: GutGutGoose Plans Pricing
  plan_count: 3
  slug: gutgutgoose-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GutGutGoose Domain Security
  slug: gutgutgoose-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gutgutgoose
tags:
- Company
- Health
- Probiotics
- Gut Microbiome
- Personalized Nutrition
- Consumer Health
- Y Combinator
website: https://gutgutgoose.com/
---
