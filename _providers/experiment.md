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
- group: auth
  href: https://artifacts.apis.io/experiment/security/experiment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/experiment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://experiment.com
- group: company
  title: Lab Notes
  type: Blog
  url: https://experiment.com/labnotes
- group: start
  title: Guide
  type: GettingStarted
  url: https://experiment.com/guide
- group: start
  title: Register
  type: SignUp
  url: https://experiment.com/register
- group: start
  title: Log in
  type: Login
  url: https://experiment.com/login
- group: operate
  title: FAQ
  type: Support
  url: https://experiment.com/faq
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://experiment.com/privacy
- group: other
  href: https://artifacts.apis.io/experiment/privacy/experiment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/experiment-privacy-policy.yml
created: '2026-07-17'
description: Experiment is an online crowdfunding platform for scientific research that connects scientists directly with backers who fund individual studies. Researchers across biology, chemistry, medicine, physics, computer science, paleontology, economics, engineering, and neuroscience post projects with goals and budgets; the public pledges funds, follows lab notes, and shares in the discoveries. Experiment (formerly Microryza) also supports university institutions and dedicated funding programs, and publishes results and updates back to funders. It was surfaced as a portfolio company of a16z, slow-ventures, and y-combinator and added to the API Evangelist network; enrichment found a live consumer website but no public developer API, docs, or well-known surface.
image: https://d1sg0ksu7mr16v.cloudfront.net/admin_uploads/fb-200-c.png
layout: provider
modified: '2026-07-19'
name: Experiment
nav: Providers
network: true
overview: 'Experiment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crowdfunding, Science, Research, and Science Funding.


  Experiment''s developer surface includes engineering blog, getting-started guide, signup flow, support, and 5 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/experiment/experiment-2026-07-25T213926.png
security:
- kind: domain-security
  name: Experiment Domain Security
  slug: experiment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: experiment
tags:
- Company
- Crowdfunding
- Science
- Research
- Science Funding
- Research Funding
- Academic Research
website: https://experiment.com
---
