---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/hioperator/hosts/hioperator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hioperator-hosts.yml
- group: build
  href: https://artifacts.apis.io/hioperator/integrations/hioperator-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hioperator-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hioperator/vendors/hioperator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hioperator-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hioperator.com/
- group: auth
  href: https://artifacts.apis.io/hioperator/security/hioperator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hioperator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hioperator.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hioperator.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.hioperator.com/blog-category/news
- group: operate
  title: ''
  type: Contact
  url: https://www.hioperator.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.hioperator.com/integrations
- group: company
  title: ''
  type: About
  url: https://www.hioperator.com/aboutus
- group: start
  title: ''
  type: Login
  url: https://app.hioperator.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hioperator
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hioperator.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hioperator.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hioperator/about/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/_hioperator
coverage:
  checked: '2026-12-16'
  detail: HiOperator publishes no API reference or contract — api.hioperator.com does not resolve, dev.hioperator.com is an internal "HiOperator Sales App", its GitHub org holds only two forks (node-slate, graphiql), and the homepage pitches custom integrations ("No APIs? No problem!") rather than a public API.
  evidence:
  - status: 200
    url: https://www.hioperator.com/
  - status: 200
    url: https://dev.hioperator.com/
  - status: 0
    url: https://api.hioperator.com/openapi.json
  - status: 200
    url: https://github.com/hioperator
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: HiOperator is a customer service company that combines AI automation with managed human agents. Its products include HiLite (auto-tagging and segmentation of inbound customer messages), HiAuto (automated conversational responses built on workflow automation, tuned LLMs and generative AI), Elite Agent (fully managed senior support agents), SMSbot (conversational support over SMS) and HiQ, an AI-driven QA monitoring product for bots and human agents. It integrates with existing 3PL, CRM, admin and order-management systems and charges per resolved conversation. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/5fd63485e589faf92a0e5a3e/5fd64acac2fe792a091f403f_logo-light%402x.png
layout: provider
modified: '2026-12-16'
name: HiOperator
nav: Providers
network: true
overview: 'HiOperator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Artificial Intelligence, Generative AI, and Automation.


  HiOperator''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
plans:
- name: HiOperator Plans Pricing
  plan_count: 0
  slug: hioperator-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: HiOperator Rate Limits
  slug: hioperator-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.4
      score: 8.2
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HiOperator Domain Security
  slug: hioperator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hioperator
tags:
- Company
- Customer Service
- Artificial Intelligence
- Generative AI
- Automation
- Chatbots
- SMS
- Quality Assurance
- Y Combinator
website: https://www.hioperator.com/
---
