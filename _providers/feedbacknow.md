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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FeedbackNow API provides endpoints for real‑time feedback capture and analytics. Documentation is available at the developer portal.
  name: FeedbackNow API
  slug: feedbacknow-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/feedbacknow/mcp/feedbacknow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/feedbacknow-mcp.yml
- group: other
  href: https://artifacts.apis.io/feedbacknow/hosts/feedbacknow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedbacknow-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedbacknow/vendors/feedbacknow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedbacknow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feedbacknow.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feedbacknow.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.feedbacknow.com/blog
- group: auth
  href: https://artifacts.apis.io/feedbacknow/security/feedbacknow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedbacknow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.feedbacknow.com/
created: '2026-12-01'
description: FeedbackNow provides real‑time feedback capture and predictive analytics for venues such as airports, hospitals, retail stores and hospitality locations. Their platform lets organizations collect customer sentiment, spot trends, and act quickly to improve experience and operational efficiency. Features include customizable feedback devices, dashboards, alerts, benchmarking and industry‑specific solutions.
image: https://cdn.prod.website-files.com/68369b61f33d96a2f0207e96/6851d62a14f9dad348eb2ce8_FeedbackNow-Social.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.feedbacknow.com.
  name: FeedbackNow MCP Server
  slug: feedbacknow-mcp-yml
modified: '2026-12-01'
name: FeedbackNow
nav: Providers
network: true
overview: 'FeedbackNow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feedback, Analytics, Real-Time, and Healthcare.


  FeedbackNow''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FeedbackNow Domain Security
  slug: feedbacknow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feedbacknow
tags:
- Company
- Feedback
- Analytics
- Real-Time
- Healthcare
- Hospitality
website: https://www.feedbacknow.com/
---
