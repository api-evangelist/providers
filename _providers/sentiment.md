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
  href: https://artifacts.apis.io/sentiment/hosts/sentiment-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sentiment-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sentiment/security/sentiment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentiment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentiment.io
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sentiment.io/book-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://www.sentiment.io/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.sentiment.io/allposts/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentiment.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentiment.io/terms/
coverage:
  checked: '2026-12-21'
  detail: GraphQL and MCP endpoints return 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://app.sentiment.io/api/graphql
  - status: 401
    url: https://app.sentiment.io/api/mcp
  reason: auth-required
  state: gated
created: '2026-12-21'
description: Sentiment is an enterprise AI software company that helps organisations automate customer service and engagement. Their platforms, Flow and Engage, enable AI‑powered assistants, multi‑channel messaging, and no‑code integrations, allowing enterprises to reduce operational costs and improve customer experiences at scale. Trusted by organisations such as Irish Water, Ucas, Debenhams Group, China Bank and Groupe SEB, Sentiment delivers AI workflow automation for large‑scale contact centres.
image: https://www.sentiment.io/wp-content/uploads/2018/09/Image-home-e1552338321294.png
layout: provider
modified: '2026-12-21'
name: Sentiment
nav: Providers
network: true
overview: 'Sentiment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Customer Service, Workflow Automation, Multi-channel Messaging, Contact Center, and Generative AI.


  Sentiment''s developer surface includes getting-started guide, support, engineering blog, and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 17.9
      score: 6.9
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sentiment Domain Security
  slug: sentiment-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: sentiment
tags:
- AI Customer Service
- Workflow Automation
- Multi-channel Messaging
- Contact Center
- Generative AI
- No‑code Integration
website: https://www.sentiment.io
---
