---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: auth
  href: https://artifacts.apis.io/emailio/security/emailio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailio-domain-security.yml
- group: company
  title: Emailio Website
  type: Website
  url: https://www.emailio.com
- group: start
  title: Request Access
  type: SignUp
  url: https://www.emailio.com
created: '2026-07-17'
description: Emailio is a Y Combinator (Winter 2014) and Thiel Fellowship-backed startup building "email built for wellness" — a consumer email client for iPhone, iPad, and Mac that centers user wellbeing and mental health rather than traditional inbox-productivity metrics. Its pre-launch landing page describes inbox management, email batching, mood tracking, one-click unsubscribe, and Smart Rule Suggestions, with early access gated behind a waitlist. Founded by Martin Stoyanov and Teo Teodosiev with a roughly five-person team, Emailio sits at the intersection of the productivity and health & wellness categories. It was surfaced as a Y Combinator portfolio company and added to the API Evangelist network as a stub for enrichment; as of this pass it exposes a consumer product only — no public API, developer portal, documentation, or SDKs could be found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emailio.png
layout: provider
modified: '2026-07-19'
name: Emailio
nav: Providers
network: true
overview: 'Emailio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Email Client, Productivity, and Health and Wellness.


  Emailio''s developer surface includes signup flow and 2 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.13
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emailio/emailio-2026-07-25T213215.png
security:
- kind: domain-security
  name: Emailio Domain Security
  slug: emailio-domain-security
  summary_line: TLSv1.3
slug: emailio
tags:
- Company
- Email
- Email Client
- Productivity
- Health and Wellness
- Consumer
- Y Combinator
- Thiel Fellowship
website: https://www.emailio.com
---
