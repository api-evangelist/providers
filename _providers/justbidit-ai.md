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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://justbidit.ai/trust
- group: agent
  href: https://artifacts.apis.io/justbidit-ai/llms/justbidit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justbidit-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/justbidit-ai/hosts/justbidit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justbidit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/justbidit-ai/vendors/justbidit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justbidit-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/justbidit-ai/security/justbidit-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/justbidit-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/justbidit-ai/security/justbidit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justbidit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justbidit.ai/
- group: start
  title: ''
  type: Login
  url: https://justbidit.ai/vendor/login
- group: operate
  title: ''
  type: Support
  url: https://justbidit.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justbidit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justbidit.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://justbidit.ai/press
- group: docs
  title: ''
  type: Documentation
  url: https://justbidit.ai/how-it-works
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine-readable contract was found on the provider's website.
  evidence:
  - status: 200
    url: https://justbidit.ai/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Bidit operates a reverse‑auction marketplace connecting consumers with local professionals across many service categories. Users post a single request and vetted vendors bid anonymously, allowing the requester to compare offers and select the best fit. The platform emphasizes transparency, free posting, and AI‑assisted routing to match needs with appropriate service providers.
image: https://justbidit.ai/static/og/bidit-home.png
layout: provider
modified: '2026-11-13'
name: Bidit
nav: Providers
network: true
overview: 'Bidit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Reverse Auction, Services, Artificial Intelligence, and Consumer.


  Bidit''s developer surface includes support, documentation, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justbidit-ai/justbidit-ai-2026-12-08T222215.png
security:
- kind: domain-security
  name: Bidit Domain Security
  slug: justbidit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bidit Trust Center
  slug: justbidit-ai-trust-center
  summary_line: GDPR
slug: justbidit-ai
tags:
- Marketplace
- Reverse Auction
- Services
- Artificial Intelligence
- Consumer
website: https://justbidit.ai/
---
