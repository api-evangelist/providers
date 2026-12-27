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
  href: https://artifacts.apis.io/autopoiesis-sciences/hosts/autopoiesis-sciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autopoiesis-sciences-hosts.yml
- group: auth
  href: https://artifacts.apis.io/autopoiesis-sciences/security/autopoiesis-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autopoiesis-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autopoiesis.science/
- group: company
  title: ''
  type: Blog
  url: https://autopoiesis.science/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autopoiesislab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autopoiesis-sciences
- group: other
  title: ''
  type: X
  url: https://x.com/autopoiesislab
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aristotle.science/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aristotle.science/privacy
coverage:
  checked: '2026-12-09'
  detail: Autopoiesis Sciences offers Aristotle only as a hosted web app at aristotle.science (a single-page app whose /api root returns a JSON 404 and whose robots.txt disallows everything but the homepage), and its autopoiesis.science site, sitemap and GitHub org (autopoiesislab, 0 public repos) publish no API docs, contract, SDK or MCP server.
  evidence:
  - status: 200
    url: https://autopoiesis.science/
  - status: 200
    url: https://autopoiesis.science/sitemap.xml
  - status: 200
    url: https://aristotle.science/
  - status: 404
    url: https://aristotle.science/api
  - status: 200
    url: https://api.github.com/orgs/autopoiesislab
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Autopoiesis Sciences is a San Francisco AI research company building AI systems for autonomous scientific discovery. It builds and operates Aristotle (aristotle.science), an AI research partner for scientists that forms hypotheses, weighs evidence and navigates scientific literature, and Columbus-1, an autonomous research system for long-horizon scientific problems. Its seed round was led by Threshold Ventures. Aristotle is offered as a hosted web application; the company publishes no public developer API, SDK or MCP server.
image: https://autopoiesis.science/assets/social/autopoiesis-social-card.png
layout: provider
modified: '2026-12-09'
name: Autopoiesis Sciences
nav: Providers
network: true
overview: 'Autopoiesis Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Scientific Research, AI Research Assistant, and Life Sciences.


  Autopoiesis Sciences'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 12.1
      score: 5.6
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Autopoiesis Sciences Domain Security
  slug: autopoiesis-sciences-domain-security
  summary_line: TLSv1.3
slug: autopoiesis-sciences
tags:
- Company
- Artificial Intelligence
- Scientific Research
- AI Research Assistant
- Life Sciences
- Machine Learning
website: https://autopoiesis.science/
---
