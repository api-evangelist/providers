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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/linkdeal-ai/well-known/linkdeal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkdeal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkdeal-ai/hosts/linkdeal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkdeal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkdeal-ai/vendors/linkdeal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkdeal-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkdeal.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.linkdeal.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linkdeal.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linkdeal.ai/privacy
- group: auth
  href: https://artifacts.apis.io/linkdeal-ai/security/linkdeal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkdeal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkdeal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://linkdeal.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://linkdeal.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://linkdeal.ai/onboard
- group: other
  title: ''
  type: SignIn
  url: https://linkdeal.ai/login
coverage:
  checked: '2026-11-17'
  detail: Docs at https://help.linkdeal.ai are rendered via JavaScript and provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://help.linkdeal.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LinkDeal monitors LinkedIn post engagement at target companies and keywords, delivering warm leads to Slack with contact details. It offers real-time intent signals without setup, starting from £19/month, aiming to make LinkedIn outreach accessible for solopreneurs and small sales teams.
image: https://staging.linkdeal.ai/og-image.png
layout: provider
modified: '2026-11-17'
name: LinkDeal
nav: Providers
network: true
overview: 'LinkDeal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Sales, Lead Generation, LinkedIn, and Software-as-a-Service.


  LinkDeal''s developer surface includes support, documentation, pricing, getting-started guide, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkdeal-ai/linkdeal-ai-2026-12-08T224817.png
security:
- kind: domain-security
  name: LinkDeal Domain Security
  slug: linkdeal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linkdeal-ai
tags:
- B2B
- Sales
- Lead Generation
- LinkedIn
- Software-as-a-Service
website: https://linkdeal.ai/
---
