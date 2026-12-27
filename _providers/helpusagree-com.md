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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Help Us Agree platform (no public machine‑readable spec found)
  name: Help Us Agree API
  slug: help-us-agree-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/helpusagree-com/llms/helpusagree-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpusagree-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/helpusagree-com/well-known/helpusagree-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helpusagree-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/helpusagree-com/hosts/helpusagree-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helpusagree-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helpusagree-com/vendors/helpusagree-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helpusagree-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpusagree.com/terms
- group: operate
  title: ''
  type: Support
  url: https://helpusagree.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpusagree.com/privacy
- group: start
  title: ''
  type: Login
  url: https://helpusagree.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://helpusagree.com/guides/car-dealer-dispute
- group: auth
  href: https://artifacts.apis.io/helpusagree-com/security/helpusagree-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpusagree-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helpusagree.com/
coverage:
  checked: '2026-11-11'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract found; attempts to fetch spec URLs returned 403.
  evidence:
  - status: 403
    url: https://api.helpusagree.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Help Us Agree provides an AI‑assisted conciliation platform that helps parties in difficult conversations reach mutually acceptable agreements. Users can create invitations, share perspectives, and receive guided suggestions from an AI conciliator. The service emphasizes privacy, safety, and legal considerations, offering tools for businesses, neighbours, and coworkers to resolve disputes constructively during a supervised beta phase.
layout: provider
modified: '2026-11-11'
name: Help Us Agree
nav: Providers
network: true
overview: 'Help Us Agree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conciliation, Dispute Resolution, and Beta.


  Help Us Agree''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helpusagree-com/helpusagree-com-2026-12-08T214324.png
security:
- kind: domain-security
  name: Help Us Agree Domain Security
  slug: helpusagree-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helpusagree-com
tags:
- Company
- Artificial Intelligence
- Conciliation
- Dispute Resolution
- Beta
website: https://helpusagree.com/
---
