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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aribadernatal-com/llms/aribadernatal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aribadernatal-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/aribadernatal-com/well-known/aribadernatal-com-sparkwise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aribadernatal-com-sparkwise-security.txt
- group: agent
  href: https://artifacts.apis.io/aribadernatal-com/well-known/aribadernatal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aribadernatal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aribadernatal-com/hosts/aribadernatal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aribadernatal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aribadernatal-com/vendors/aribadernatal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aribadernatal-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aribadernatal.com/docs/CS-08-269.pdf
- group: auth
  href: https://artifacts.apis.io/aribadernatal-com/security/aribadernatal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aribadernatal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aribadernatal.com/
- group: company
  title: ''
  type: Blog
  url: https://aribadernatal.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://aribadernatal.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aribn
coverage:
  checked: '2026-11-02'
  detail: The site is a personal portfolio with no public API documentation.
  evidence:
  - status: 200
    url: https://aribadernatal.com/
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: Ari Bader-Natal designs and builds venues for learning, creating new forms of collaborative education. As co‑founder and CTO of Sparkwise, they automate live group learning to scale active engagement for skill development in business, AI, and more. Previously founding CTO of a fully‑online competency‑based college for working adults, and the first employee and Chief Learning Scientist at Minerva, they have seven years experience creating tools for learning, including Minerva’s Forum and formative assessment suites. Their work spans education technology, open‑source contributions, and thought leadership in learning design.
image: https://aribadernatal.com/public/images/social_card.jpg
layout: provider
modified: '2026-11-01'
name: Ari Bader-Natal
nav: Providers
network: true
overview: 'Ari Bader-Natal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Learning, Technology, Design, and Founder.


  Ari Bader-Natal''s developer surface includes documentation, engineering blog, support, and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 18.4
      score: 9.7
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aribadernatal-com/aribadernatal-com-2026-12-08T192820.png
security:
- kind: domain-security
  name: Ari Bader-Natal Domain Security
  slug: aribadernatal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aribadernatal-com
tags:
- Education
- Learning
- Technology
- Design
- Founder
website: https://aribadernatal.com/
---
