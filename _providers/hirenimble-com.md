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
- group: design
  href: https://artifacts.apis.io/hirenimble-com/components/hirenimble-com-components.yml
  title: ''
  type: Components
  url: components/hirenimble-com-components.yml
- group: operate
  href: https://artifacts.apis.io/hirenimble-com/changelog/hirenimble-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hirenimble-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hirenimble-com/llms/hirenimble-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirenimble-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/hirenimble-com/well-known/hirenimble-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hirenimble-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/hirenimble-com/well-known/hirenimble-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirenimble-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirenimble-com/hosts/hirenimble-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirenimble-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hirenimble-com/integrations/hirenimble-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hirenimble-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hirenimble-com/vendors/hirenimble-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirenimble-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hirenimble.com/
- group: auth
  href: https://artifacts.apis.io/hirenimble-com/security/hirenimble-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirenimble-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hirenimble.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hirenimble.com/blog/teachers
- group: company
  title: ''
  type: Blog
  url: https://www.hirenimble.com/blog/districts
- group: start
  title: ''
  type: Login
  url: https://app.hirenimble.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.hirenimble.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://www.hirenimble.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hirenimble.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hirenimble.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hirenimble.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hirenimble
- group: other
  title: ''
  type: X
  url: https://x.com/Nimblek12
created: '2026-12-16'
description: Nimble (hirenimble.com) is a K-12 teacher hiring platform that partners with state departments of education to connect schools and teachers. It gives teachers one hub to manage their job search, helps districts and principals reach qualified candidates and fill roles faster, and gives state DOEs real-time statewide workforce insight. Nimble operates in states including Arkansas, Indiana, Missouri, Ohio and Oklahoma and was backed by Y Combinator (Summer 2017).
image: https://cdn.prod.website-files.com/607f6637e2869bfe6f3b827d/694af9c54a05b53e005e552d_Nimble%20%7C%20Bright%20Future%20Start%20with%20Great%20Teachers.png
layout: provider
modified: '2026-12-16'
name: Nimble
nav: Providers
network: true
overview: 'Nimble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, K-12, Teacher Hiring, and Recruiting.


  Nimble''s developer surface includes changelog, documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: Nimble Plans Pricing
  plan_count: 0
  slug: hirenimble-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Nimble Rate Limits
  slug: hirenimble-com-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 18.4
      score: 15.7
      weight: 0.15
    base: 20.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nimble Domain Security
  slug: hirenimble-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hirenimble-com
tags:
- Company
- Education
- K-12
- Teacher Hiring
- Recruiting
- Workforce Analytics
- EdTech
website: https://www.hirenimble.com/
---
