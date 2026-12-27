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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kaleto-ai/llms/kaleto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaleto-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaleto-ai/well-known/kaleto-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaleto-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaleto-ai/hosts/kaleto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaleto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaleto-ai/vendors/kaleto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaleto-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaleto.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaleto.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.kaleto.ai/blog
- group: auth
  href: https://artifacts.apis.io/kaleto-ai/security/kaleto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaleto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaleto.ai/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or OpenAPI spec was found; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://api.kaleto.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Kaleto is a platform that connects families with camps, classes, and enrichment programs, helping providers fill seats and manage bookings through an AI‑powered chat interface. It offers searchable listings, waitlist sign‑ups, and upcoming features for payments and scheduling, aiming to simplify activity discovery for parents and streamline enrollment for providers.
image: https://www.kaleto.ai/opengraph-image
layout: provider
modified: '2026-11-13'
name: Kaleto
nav: Providers
network: true
overview: 'Kaleto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Marketplace, Artificial Intelligence, and Booking.


  Kaleto''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaleto-ai/kaleto-ai-2026-12-08T222345.png
security:
- kind: domain-security
  name: Kaleto Domain Security
  slug: kaleto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaleto-ai
tags:
- Company
- Education
- Marketplace
- Artificial Intelligence
- Booking
- Parenting
website: https://kaleto.ai/
---
