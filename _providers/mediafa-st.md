---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mediafa-st/plans/mediafa-st-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediafa-st-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mediafa-st/authentication/mediafa-st-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mediafa-st-authentication.yml
- group: design
  href: https://artifacts.apis.io/mediafa-st/conformance/mediafa-st-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediafa-st-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mediafa-st/llms/mediafa-st-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediafa-st-llms.txt
- group: agent
  href: https://artifacts.apis.io/mediafa-st/well-known/mediafa-st-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediafa-st-well-known.yml
- group: other
  href: https://artifacts.apis.io/mediafa-st/hosts/mediafa-st-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediafa-st-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediafa-st/vendors/mediafa-st-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediafa-st-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mediafa.st/how-to-connect-reddit-to-chatgpt
- group: auth
  href: https://artifacts.apis.io/mediafa-st/security/mediafa-st-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediafa-st-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediafa.st/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mediafa.st/reddit-marketing-for-professionals/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.mediafa.st/documentation
- group: start
  title: ''
  type: Login
  url: https://www.mediafa.st/Login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mediafa.st/pricing-page-analyzer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediafa.st/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediafa.st/terms-and-conditions
coverage:
  checked: '2026-11-18'
  detail: The website renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.mediafa.st
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MediaFast is a Reddit marketing platform that helps users grow their subreddits without bans. It monitors Reddit 24/7 for relevant threads, drafts rule‑safe posts, and automates engagement, offering a SaaS solution for marketers and community managers.
image: https://www.mediafa.st/OG.png
layout: provider
modified: '2026-11-18'
name: MediaFast
nav: Providers
network: true
overview: 'MediaFast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Reddit, Marketing, Software-as-a-Service, Community, and Automation.


  MediaFast''s developer surface includes authentication, getting-started guide, documentation, pricing, and 12 more developer resources.'
plans:
- name: MediaFast Plans Pricing
  plan_count: 9
  slug: mediafa-st-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mediafa-st/mediafa-st-2026-12-08T230536.png
security:
- kind: authentication
  name: MediaFast Authentication
  slug: mediafa-st-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MediaFast Domain Security
  slug: mediafa-st-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mediafa-st
tags:
- Reddit
- Marketing
- Software-as-a-Service
- Community
- Automation
website: https://mediafa.st/
---
