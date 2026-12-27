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
  href: https://artifacts.apis.io/turing-college/well-known/turing-college-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/turing-college-help-security.txt
- group: docs
  title: ''
  type: Documentation
  url: https://dev.turingcollege.com/
- group: commercial
  href: https://artifacts.apis.io/turing-college/plans/turing-college-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turing-college-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/turing-college/llms/turing-college-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turing-college-llms.txt
- group: agent
  href: https://artifacts.apis.io/turing-college/well-known/turing-college-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turing-college-well-known.yml
- group: other
  href: https://artifacts.apis.io/turing-college/hosts/turing-college-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/turing-college-hosts.yml
- group: other
  href: https://artifacts.apis.io/turing-college/vendors/turing-college-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/turing-college-vendors.yml
- group: auth
  href: https://artifacts.apis.io/turing-college/security/turing-college-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turing-college-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.turingcollege.com/
- group: company
  title: ''
  type: Blog
  url: https://www.turingcollege.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.turingcollege.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.turingcollege.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turingcollege.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TuringCollege
- group: operate
  title: ''
  type: Contact
  url: https://www.turingcollege.com/contacts
- group: other
  title: ''
  type: Leadership
  url: https://www.turingcollege.com/team
- group: commercial
  title: ''
  type: Pricing
  url: https://www.turingcollege.com/financing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.turingcollege.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Turing College is an online education company whose only machine-facing hosts are its learner platform login (dev.turingcollege.com, titled "Turing College Intra") and an Intercom help centre; its site, llms.txt, sitemap and single-repo GitHub org name no developer API, docs or contract.
  evidence:
  - status: 200
    url: https://www.turingcollege.com/llms.txt
  - status: 200
    url: https://dev.turingcollege.com/
  - status: 403
    url: https://dev.turingcollege.com/mcp
  - status: 200
    url: https://www.turingcollege.com/sitemap.xml
  - status: 200
    url: https://github.com/TuringCollege
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Turing College is an online learning company offering mentor-led, project-based programmes in AI engineering, data science, data analytics, AI for business, cybersecurity and AI ethics for working professionals, plus team upskilling for employers, UK apprenticeships and German Bildungsgutschein-funded courses. It runs a learner platform (Turing College Intra) for enrolled students but publishes no public developer API, SDK or machine-readable contract. Backed by Y Combinator.
image: https://www.turingcollege.com/opengraph-image.png
layout: provider
modified: '2026-12-24'
name: Turing College
nav: Providers
network: true
overview: 'Turing College is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, EdTech, and Data Science.


  Turing College''s developer surface includes documentation, engineering blog, support, pricing, and 14 more developer resources.'
plans:
- name: Turing College Plans Pricing
  plan_count: 2
  slug: turing-college-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 18.4
      score: 17.6
      weight: 0.15
    base: 20.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turing College Domain Security
  slug: turing-college-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turing-college
tags:
- Company
- Education
- E-Learning
- EdTech
- Data Science
- Artificial Intelligence
- Bootcamps
website: https://www.turingcollege.com/
---
